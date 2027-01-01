/**
 * Grok Live Stage Auth Proxy + Scene Bridge (stage_proxy.mjs)
 * Listens on 127.0.0.1:8090, proxies authenticated HTTP & WebSocket traffic to
 * Epic PixelStreaming SignallingWebServer on 127.0.0.1:8080, and exposes:
 *   POST /api/stage/command  - load_scene (runs scene_compile.py) or play/pause/restart/camera
 *   GET  /api/stage/status   - current UE stage status
 */
import http from "node:http";
import net from "node:net";
import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import { spawn } from "node:child_process";

const PS_DIR = "C:\\AI\\Tools\\anim-studio\\pixelstream";
const ENGINE_DIR = "C:\\AI\\Tools\\anim-studio\\grok_engine";
const LIB_DIR = path.join(PS_DIR, "repo_sync", "web", "public", "animation", "dbzs", "aidiscussion", "grok", "process", "move_library_v1");
const SKEL_INFO = path.join(ENGINE_DIR, "skeleton_info.json");
const COMPILE_PY = path.join(ENGINE_DIR, "scene_compile.py");
const OUT_COMPILED = path.join(ENGINE_DIR, "scene_compiled.json");
const OUT_CHAIN = path.join(PS_DIR, "last_resolved_chain.json");
const INCOMING_SCRIPT = path.join(PS_DIR, "incoming_scene_script.json");
const CMD_PATH = path.join(PS_DIR, "stage_cmd.json");
const STATUS_PATH = path.join(PS_DIR, "stage_status.json");
const TOKEN_PATH = path.join(PS_DIR, "token.txt");

const LISTEN_HOST = "127.0.0.1";
const LISTEN_PORT = Number(process.env.STAGE_PROXY_PORT || 8090);
const SWS_HOST = "127.0.0.1";
const SWS_PORT = Number(process.env.SWS_PORT || 8080);

const TOKEN = fs.readFileSync(TOKEN_PATH, "utf8").trim();
if (!TOKEN || TOKEN.length < 16) {
  console.error("Invalid or missing token in", TOKEN_PATH);
  process.exit(1);
}

const ALLOWED_ORIGINS = new Set([
  "https://www.necogoode.com",
  "https://necogoode.com",
  "http://localhost:3000",
  "http://127.0.0.1:8090"
]);

function safeEqual(a, b) {
  if (typeof a !== "string" || typeof b !== "string") return false;
  const ab = Buffer.from(a);
  const bb = Buffer.from(b);
  if (ab.length !== bb.length) return false;
  return crypto.timingSafeEqual(ab, bb);
}

function parseCookies(cookieHeader) {
  const out = {};
  if (!cookieHeader) return out;
  for (const part of cookieHeader.split(";")) {
    const idx = part.indexOf("=");
    if (idx > 0) out[part.slice(0, idx).trim()] = decodeURIComponent(part.slice(idx + 1).trim());
  }
  return out;
}

function extractToken(req) {
  const url = new URL(req.url || "/", "http://127.0.0.1");
  const qTok = url.searchParams.get("token");
  if (qTok && safeEqual(qTok, TOKEN)) return { ok: true, via: "query" };
  const hTok = req.headers["x-stage-token"];
  if (typeof hTok === "string" && safeEqual(hTok.trim(), TOKEN)) return { ok: true, via: "header" };
  const auth = req.headers["authorization"];
  if (typeof auth === "string" && auth.startsWith("Bearer ") && safeEqual(auth.slice(7).trim(), TOKEN)) {
    return { ok: true, via: "bearer" };
  }
  const cookies = parseCookies(req.headers["cookie"]);
  if (cookies["ps_stage_token"] && safeEqual(cookies["ps_stage_token"], TOKEN)) {
    return { ok: true, via: "cookie" };
  }
  return { ok: false, via: null };
}

function setCors(req, res) {
  const origin = req.headers["origin"];
  if (origin && ALLOWED_ORIGINS.has(origin)) {
    res.setHeader("Access-Control-Allow-Origin", origin);
    res.setHeader("Access-Control-Allow-Credentials", "true");
    res.setHeader("Vary", "Origin");
  }
  res.setHeader("Access-Control-Allow-Methods", "GET, POST, OPTIONS");
  res.setHeader("Access-Control-Allow-Headers", "Content-Type, X-Stage-Token, Authorization");
}

function runWorker(scriptObj) {
  return new Promise((resolve, reject) => {
    const sock = net.connect({ host: "127.0.0.1", port: 18765 });
    let buf = "";
    const timer = setTimeout(() => { sock.destroy(); reject(new Error("stage worker timeout")); }, 120000);
    sock.on("connect", () => {
      sock.write(JSON.stringify({ scene_script: scriptObj }) + "\n");
    });
    sock.on("data", d => { buf += d.toString("utf8"); });
    sock.on("error", err => { clearTimeout(timer); reject(err); });
    sock.on("close", () => {
      clearTimeout(timer);
      if (!buf.trim()) { reject(new Error("stage worker closed without a response")); return; }
      try {
        const resp = JSON.parse(buf.trim().split("\n").pop());
        if (!resp.ok) reject(new Error(resp.error || "stage worker failed"));
        else resolve(resp);
      } catch (e) { reject(e); }
    });
  });
}

function runCompile(scriptObj) {
  return runWorker(scriptObj).catch(err => {
    console.error("[stage] warm worker unavailable, falling back to python:", err && err.message || err);
    return runCompileSpawn(scriptObj);
  });
}

function runCompileSpawn(scriptObj) {
  return new Promise((resolve, reject) => {
    const t0 = Date.now();
    fs.writeFileSync(INCOMING_SCRIPT, JSON.stringify(scriptObj, null, 2), "utf8");
    const args = [
      COMPILE_PY,
      "--script", INCOMING_SCRIPT,
      "--out-compiled", OUT_COMPILED,
      "--out-chain", OUT_CHAIN,
      "--lib", LIB_DIR,
      "--skel-info", SKEL_INFO
    ];
    const child = spawn("python", args, { windowsHide: true });
    let stdout = "", stderr = "";
    child.stdout.on("data", d => { stdout += d.toString(); });
    child.stderr.on("data", d => { stderr += d.toString(); });
    child.on("close", code => {
      const compile_ms = Date.now() - t0;
      if (code === 0) {
        resolve({ compile_ms, stdout: stdout.slice(-800), scene_id: scriptObj.scene_id || "live_scene" });
      } else {
        reject(new Error(`scene_compile.py exited ${code}: ${(stderr || stdout).slice(-800)}`));
      }
    });
    child.on("error", reject);
  });
}

const BRIDGE_JS = `
(function() {
  const params = new URLSearchParams(window.location.search);
  const tok = params.get("token") || "";
  if (tok) {
    const OrigWS = window.WebSocket;
    window.WebSocket = function(url, protocols) {
      try {
        const u = new URL(url, window.location.href);
        if (u.host === window.location.host && !u.searchParams.has("token")) {
          u.searchParams.set("token", tok);
        }
        return protocols !== undefined ? new OrigWS(u.toString(), protocols) : new OrigWS(u.toString());
      } catch {
        return protocols !== undefined ? new OrigWS(url, protocols) : new OrigWS(url);
      }
    };
    window.WebSocket.prototype = OrigWS.prototype;
    Object.assign(window.WebSocket, OrigWS);
  }

  async function sendStageCommand(raw) {
    const payload = typeof raw === "string" ? JSON.parse(raw) : raw;
    const url = "/api/stage/command" + (tok ? ("?token=" + encodeURIComponent(tok)) : "");
    const resp = await fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });
    const data = await resp.json().catch(() => ({ ok: false, status: resp.status }));
    if (window.parent && window.parent !== window) {
      window.parent.postMessage({ type: "stage_ack", request_type: payload && payload.type, ...data }, "*");
    }
    return data;
  }

  window.sendStageCommand = sendStageCommand;

  // Hook PixelStreaming emitUIInteraction if called directly on window
  const origEmit = window.emitUIInteraction;
  window.emitUIInteraction = function(descriptor) {
    try {
      const obj = typeof descriptor === "string" ? JSON.parse(descriptor) : descriptor;
      if (obj && obj.type && ["load_scene","play","pause","restart","camera"].includes(obj.type)) {
        sendStageCommand(obj).catch(err => console.error("[stage-bridge]", err));
      }
    } catch {}
    if (typeof origEmit === "function") return origEmit.apply(this, arguments);
  };

  // Listen for postMessage from parent (e.g. https://www.necogoode.com/animation/automate/)
  window.addEventListener("message", function(ev) {
    try {
      const data = typeof ev.data === "string" ? JSON.parse(ev.data) : ev.data;
      if (!data || !data.type) return;
      if (["load_scene","play","pause","restart","camera"].includes(data.type)) {
        sendStageCommand(data).catch(err => console.error("[stage-bridge]", err));
      }
    } catch {}
  });
})();
`;

const server = http.createServer(async (req, res) => {
  setCors(req, res);
  if (req.method === "OPTIONS") {
    res.writeHead(204);
    res.end();
    return;
  }

  const auth = extractToken(req);
  if (!auth.ok) {
    res.writeHead(401, { "Content-Type": "text/plain" });
    res.end("Unauthorized: valid stage token required.");
    return;
  }

  const parsedUrl = new URL(req.url || "/", "http://127.0.0.1");
  const pathname = parsedUrl.pathname;

  // Serve injected bridge script
  if (pathname === "/stage-bridge.js") {
    res.writeHead(200, { "Content-Type": "application/javascript; charset=utf-8", "Cache-Control": "no-store" });
    res.end(BRIDGE_JS);
    return;
  }

  // Stage status endpoint
  if (pathname === "/api/stage/status" && req.method === "GET") {
    let status = { state: "starting" };
    try { status = JSON.parse(fs.readFileSync(STATUS_PATH, "utf8")); } catch {}
    res.writeHead(200, { "Content-Type": "application/json", "Cache-Control": "no-store" });
    res.end(JSON.stringify({ ok: true, stage: status }));
    return;
  }

  // Stage command endpoint
  if (pathname === "/api/stage/command" && req.method === "POST") {
    const chunks = [];
    let size = 0;
    req.on("data", c => {
      size += c.length;
      if (size <= 5 * 1024 * 1024) chunks.push(c);
    });
    req.on("end", async () => {
      try {
        const body = JSON.parse(Buffer.concat(chunks).toString("utf8"));
        const type = String(body.type || "").toLowerCase();
        if (type === "load_scene") {
          const scriptObj = body.scene_script || body;
          const result = await runCompile(scriptObj);
          res.writeHead(200, { "Content-Type": "application/json" });
          res.end(JSON.stringify({ ok: true, type: "load_scene", ...result }));
          return;
        }
        if (["play", "pause", "restart", "camera"].includes(type)) {
          const cmd = { ...body, type, ts: Date.now() };
          const tmp = CMD_PATH + ".tmp";
          fs.writeFileSync(tmp, JSON.stringify(cmd, null, 2), "utf8");
          fs.renameSync(tmp, CMD_PATH);
          res.writeHead(200, { "Content-Type": "application/json" });
          res.end(JSON.stringify({ ok: true, command: cmd }));
          return;
        }
        res.writeHead(400, { "Content-Type": "application/json" });
        res.end(JSON.stringify({ ok: false, error: "Unsupported command type: " + type }));
      } catch (err) {
        res.writeHead(500, { "Content-Type": "application/json" });
        res.end(JSON.stringify({ ok: false, error: String(err && err.message || err) }));
      }
    });
    return;
  }

  // Reverse proxy everything else to SignallingWebServer
  const cleanSearch = new URLSearchParams(parsedUrl.searchParams);
  cleanSearch.delete("token");
  const targetPath = pathname + (cleanSearch.toString() ? "?" + cleanSearch.toString() : "");

  const proxyReq = http.request({
    hostname: SWS_HOST,
    port: SWS_PORT,
    path: targetPath,
    method: req.method,
    headers: { ...req.headers, host: `${SWS_HOST}:${SWS_PORT}`, "accept-encoding": "identity" }
  }, proxyRes => {
    const headers = { ...proxyRes.headers };
    delete headers["x-frame-options"];
    headers["content-security-policy"] = "frame-ancestors 'self' https://www.necogoode.com https://necogoode.com";
    if (auth.via === "query") {
      headers["set-cookie"] = `ps_stage_token=${TOKEN}; Path=/; HttpOnly; SameSite=None; Secure`;
    }
    const ct = String(headers["content-type"] || "");
    if (ct.includes("text/html")) {
      const bodyChunks = [];
      proxyRes.on("data", c => bodyChunks.push(c));
      proxyRes.on("end", () => {
        let html = Buffer.concat(bodyChunks).toString("utf8");
        const tag = '<script src="/stage-bridge.js"></script>';
        if (html.includes("</head>")) {
          html = html.replace("</head>", tag + "</head>");
        } else {
          html = tag + html;
        }
        const buf = Buffer.from(html, "utf8");
        headers["content-length"] = String(buf.length);
        res.writeHead(proxyRes.statusCode || 200, headers);
        res.end(buf);
      });
    } else {
      res.writeHead(proxyRes.statusCode || 200, headers);
      proxyRes.pipe(res);
    }
  });
  proxyReq.on("error", err => {
    res.writeHead(502, { "Content-Type": "text/plain" });
    res.end("SignallingWebServer unavailable: " + err.message);
  });
  req.pipe(proxyReq);
});

// WebSocket proxy with token check
server.on("upgrade", (req, socket, head) => {
  const auth = extractToken(req);
  if (!auth.ok) {
    socket.write("HTTP/1.1 401 Unauthorized\r\nConnection: close\r\n\r\n");
    socket.destroy();
    return;
  }
  const parsedUrl = new URL(req.url || "/", "http://127.0.0.1");
  const cleanSearch = new URLSearchParams(parsedUrl.searchParams);
  cleanSearch.delete("token");
  const targetPath = parsedUrl.pathname + (cleanSearch.toString() ? "?" + cleanSearch.toString() : "");

  const upstream = net.connect(SWS_PORT, SWS_HOST, () => {
    const hdrLines = [`${req.method} ${targetPath} HTTP/1.1`];
    for (let i = 0; i < req.rawHeaders.length; i += 2) {
      const k = req.rawHeaders[i];
      const v = req.rawHeaders[i + 1];
      if (k.toLowerCase() === "host") {
        hdrLines.push(`Host: ${SWS_HOST}:${SWS_PORT}`);
      } else {
        hdrLines.push(`${k}: ${v}`);
      }
    }
    upstream.write(hdrLines.join("\r\n") + "\r\n\r\n");
    if (head && head.length) upstream.write(head);
    upstream.pipe(socket);
    socket.pipe(upstream);
  });
  upstream.on("error", () => socket.destroy());
  socket.on("error", () => upstream.destroy());
});

server.listen(LISTEN_PORT, LISTEN_HOST, () => {
  console.log(`[stage_proxy] Listening on http://${LISTEN_HOST}:${LISTEN_PORT} -> SWS ${SWS_HOST}:${SWS_PORT}`);
});
