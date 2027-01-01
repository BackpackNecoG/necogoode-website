/** Deterministic beat parser + library matcher.
 *  A later LLM choreographer can replace resolveBeats(); the compiler only
 *  needs beat objects with actor / action / target / move_id. */

export const DEFAULT_CAST = [
  { id: 'Dark', slot: 'A', body: 'adult_humanoid', skin: 'dark' },
  { id: 'Shadow', slot: 'B', body: 'adult_humanoid', skin: 'shadow' },
];

const SYNONYMS = {
  jab: ['jab', 'jabs', 'jabbing', 'lead'],
  cross: ['cross', 'crosses', 'rear'],
  hook: ['hook', 'hooks'],
  uppercut: ['uppercut', 'uppercuts'],
  punch: ['punch', 'punches', 'punching', 'strike', 'strikes', 'hits', 'hit'],
  kick: ['kick', 'kicks', 'kicking'],
  knee: ['knee', 'knees', 'kneeing'],
  slip: ['slip', 'slips', 'slipping'],
  dodge: ['dodge', 'dodges', 'evade', 'evades', 'weave', 'weaves'],
  sway: ['sway', 'sways', 'lean'],
  block: ['block', 'blocks', 'blocking', 'guard', 'guards', 'cover'],
  dash: ['dash', 'dashes', 'explode', 'explodes'],
  walk: ['walk', 'walks', 'steps', 'step'],
  circle: ['circle', 'circles', 'circling'],
  clinch: ['clinch', 'clinches', 'collar'],
  stagger: ['stagger', 'staggers', 'stumbles'],
  knockdown: ['knockdown', 'knocked', 'falls', 'fall', 'drops'],
  getup: ['getup', 'rises', 'stands'],
  sweep: ['sweep', 'sweeps'],
};

const REGION_WORDS = {
  face: ['face', 'nose', 'chin', 'jaw', 'head'],
  head: ['head', 'face', 'temple'],
  body: ['body', 'chest', 'ribs', 'gut', 'torso'],
  legs: ['leg', 'legs', 'shin', 'thigh'],
};

export function parseScript(text, cast = DEFAULT_CAST) {
  const names = cast.map((c) => c.id);
  const raw = String(text || '').replace(/\s+/g, ' ').trim();
  if (!raw) return [];
  const chunks = raw
    .split(/(?<=[.!?])\s+|,\s+|;\s+|\s+\bthen\b\s+|\s+\band then\b\s+/i)
    .map((s) => s.trim())
    .filter(Boolean);
  const beats = [];
  for (const chunk of chunks) {
    const lower = chunk.toLowerCase();
    let actor = names.find((n) => lower.startsWith(n.toLowerCase())) || null;
    if (!actor) actor = names.find((n) => lower.includes(n.toLowerCase())) || names[0];
    let target = null;
    for (const n of names) {
      if (n === actor) continue;
      if (new RegExp('\\b' + n + '\\b', 'i').test(chunk)) target = n;
    }
    let region = null;
    for (const [reg, words] of Object.entries(REGION_WORDS)) {
      if (words.some((w) => new RegExp('\\b' + w + '\\b', 'i').test(chunk))) { region = reg; break; }
    }
    const action = chunk.replace(new RegExp('^' + actor + '\\s+', 'i'), '').trim();
    beats.push({
      actor,
      action,
      target,
      region,
      raw: chunk,
      move_id: null,
    });
  }
  return beats;
}

function tokens(s) {
  return String(s || '').toLowerCase().split(/[^a-z0-9]+/).filter((t) => t.length > 1);
}

function expandAction(action) {
  const toks = tokens(action);
  const extra = [];
  for (const [canon, syn] of Object.entries(SYNONYMS)) {
    if (toks.some((t) => syn.includes(t) || t === canon)) extra.push(canon, ...syn);
  }
  return new Set([...toks, ...extra]);
}

function tagHaySafe(move) {
  return ((move.tags || []).join(' ') + ' ' + move.move_id + ' ' + (move.lookup_phrase || '')).toLowerCase();
}

function intentText(intent) {
  if (!intent) return '';
  if (typeof intent === 'string') return intent;
  return [intent.action, intent.strike_type, intent.target, (intent.keywords || []).join(' ')].join(' ');
}

function haystack(move) {
  return [
    move.move_id,
    move.display_name,
    move.lookup_phrase,
    intentText(move.intent),
    move.scene_role,
    move.target_region,
    (move.tags || []).join(' '),
  ].join(' ').toLowerCase();
}

export function scoreMove(beat, move) {
  const want = expandAction(beat.action + ' ' + (beat.region || '') + ' ' + (beat.raw || ''));
  const hay = haystack(move);
  let score = 0;
  for (const t of want) {
    if (hay.includes(t)) score += t.length > 4 ? 4 : 2;
  }
  if (beat.move_id && beat.move_id === move.move_id) score += 100;
  if (beat.region) {
    const tr = String(move.target_region || '').toLowerCase();
    if (tr.includes(beat.region) || (beat.region === 'face' && /nose|head|face|chin/.test(tr))) score += 6;
  }
  if (move.quality_class === 'A') score += 3;
  if (move.layer_mode === 'overlay' && /jab|cross|hook|punch/.test(beat.action)) score += 1;
  const tags = (move.tags || []).map((t) => String(t).toLowerCase());
  if (tags.includes('two_actor') || tags.includes('two_person')) score += 1;
  /* Prefer clips that can actually preview. */
  if (tags.includes('mocap_l4') || tags.includes('roundtrip_capture') || tags.includes('62_bones')) score += 2;
  if (move.scene_role === 'beat') score += 1;
  if (move.scene_role === 'filler' || move.scene_role === 'transition') score -= 1;
  /* Role hints from verbs. */
  const act = String(beat.action || '').toLowerCase();
  if (/slip|dodge|sway/.test(act) && /dodge|slip|sway|evasion/.test(hay)) score += 8;
  if (/knee/.test(act) && /knee/.test(hay)) score += 8;
  if (/knee/.test(act) && /knee_strike|rising_knee/.test(tagHaySafe(move))) score += 14;
  if (/knee/.test(act) && /struggle|hands_knees/.test(tagHaySafe(move))) score -= 24;
  if (move.quality === 'catalogue_rejected' || (move.tags || []).includes('catalogue_rejected')) score -= 20;
  if (/jab/.test(act) && /\bjab/.test(hay)) score += 10;
  if (/block|guard/.test(act) && /block|guard/.test(hay)) score += 6;
  const tagHay = ((move.tags || []).join(' ') + ' ' + move.move_id).toLowerCase();
  const defenseMove = /dodge|slip|sway|evasion/.test(tagHay);
  const attackAct = /jab|punch|cross|hook|kick|knee|uppercut/.test(act) && !/slip|dodge|block|sway/.test(act);
  if (attackAct && defenseMove) score -= 30;
  if (/slip|dodge|sway/.test(act) && !defenseMove && /jab|punch|kick|knee/.test(tagHay)) score -= 12;
  if (/jab/.test(act) && /\bjab\b/.test(tagHay)) score += 8;
  return score;
}

export function matchBeat(beat, moves, opts = {}) {
  const ranked = moves
    .map((m) => ({ move: m, score: scoreMove(beat, m) }))
    .filter((x) => x.score > 0)
    .sort((a, b) => b.score - a.score || a.move.move_id.localeCompare(b.move.move_id));
  const top = ranked.slice(0, opts.limit || 8);
  return {
    move: top[0] ? top[0].move : null,
    score: top[0] ? top[0].score : 0,
    alternatives: top.map((x) => ({ move_id: x.move.move_id, display_name: x.move.display_name, score: x.score })),
  };
}

export function posturesCompatible(prevClipOrEntry, nextEntry) {
  const exitPosture = (prevClipOrEntry.end_posture
    || (prevClipOrEntry.end_relative_pose && prevClipOrEntry.end_relative_pose.posture)
    || (prevClipOrEntry.exit_conditions && prevClipOrEntry.exit_conditions.postures && prevClipOrEntry.exit_conditions.postures[0])
    || 'standing');
  const entryPosts = (nextEntry.entry_conditions && nextEntry.entry_conditions.postures)
    || [nextEntry.start_posture || (nextEntry.start_relative_pose && nextEntry.start_relative_pose.posture) || 'standing'];
  if (entryPosts.includes('any') || entryPosts.includes(exitPosture)) return { ok: true, reason: '' };
  /* standing <-> clinch often bridged; still flag. */
  return { ok: false, reason: exitPosture + ' -> ' + entryPosts.join('|') };
}

export function findBridge(moves, fromPosture, toPosture) {
  const wantFrom = fromPosture || 'standing';
  const wantTo = toPosture || 'standing';
  const scored = [];
  for (const m of moves) {
    const role = m.scene_role || '';
    const tags = (m.tags || []).join(' ').toLowerCase();
    const start = m.start_posture || 'standing';
    const end = m.end_posture || 'standing';
    let s = 0;
    if (role === 'transition' || role === 'filler') s += 5;
    if (start === wantFrom) s += 4;
    if (end === wantTo) s += 4;
    if (wantFrom === wantTo && /guard|stance|idle/.test(tags + ' ' + m.move_id)) s += 3;
    if (wantFrom !== 'standing' && wantTo === 'standing' && /getup|get_up|recover/.test(tags + m.move_id)) s += 6;
    if (wantFrom === 'standing' && wantTo === 'clinch' && /clinch/.test(tags)) s += 6;
    if (s > 0) scored.push({ m, s });
  }
  scored.sort((a, b) => b.s - a.s);
  return scored[0] ? scored[0].m : null;
}

/** Hook point: swap this for an LLM choreographer later. */
export async function resolveBeats(text, ctx) {
  if (typeof globalThis.StudioChoreographer === 'object' && typeof globalThis.StudioChoreographer.resolveBeats === 'function') {
    return globalThis.StudioChoreographer.resolveBeats(text, ctx);
  }
  const cast = (ctx && ctx.cast) || DEFAULT_CAST;
  const moves = (ctx && ctx.moves) || [];
  const beats = parseScript(text, cast);
  return beats.map((b) => {
    const hit = matchBeat(b, moves);
    return { ...b, move_id: hit.move ? hit.move.move_id : null, match: hit };
  });
}

export function compatibleSwaps(currentId, moves, beat) {
  const current = moves.find((m) => m.move_id === currentId);
  const ranked = moves
    .map((m) => ({ move: m, score: scoreMove(beat || { action: current ? current.lookup_phrase : '' }, m) }))
    .filter((x) => x.move.move_id !== currentId && x.score > 2)
    .sort((a, b) => b.score - a.score)
    .slice(0, 12);
  return ranked.map((x) => x.move);
}
