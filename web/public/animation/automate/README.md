# Fight Studio (`/animation/automate/`)

Phone-friendly browser studio for Neco Goode's anime fight engine. The main preview is the live Unreal Pixel Streaming stage from the laptop. The three.js mannequin view is only a collapsed skeleton fallback. AI may write a script later; motion comes from the move library, deterministic chaining, and the Unreal stage. There is no AI video in this page.

Live URL (after deploy + role grant): [https://www.necogoode.com/animation/automate/](https://www.necogoode.com/animation/automate/)

## Use

1. Open `/animation/` and tap **Fight Studio**, or go straight to `/animation/automate/`.
2. Sign in with GitHub. The page and `/api/studio/*` require the Static Web Apps role `studio_owner`.
3. Start the laptop stage with `start_live_stage.bat`. The studio reads `config/live_stage.json` through `/api/studio/live-stage` and embeds the tunnel iframe.
4. **Draft**: type or speak beats such as `Dark jabs, Shadow slips, Shadow knees Dark in the face`. **Preview** resolves the chain and sends `load_scene` to the live stage. Play, Pause, Restart, and camera buttons control the stream.
5. **Library**: search/filter every move. The collapsed **Quick skeleton preview** can still play a single clip on generic mannequins.
6. Tap a chain row to swap in another compatible move.
7. Save **input**, **in_progress**, or **Approve → Unreal**.

If the stage is offline, the page says: `Live stage offline. Run start_live_stage.bat on the laptop.`

The mannequins are a simple capsule rig built from library joint/bone data. They are not Epic's UE Mannequin mesh.

## Scene script format

`scene_script_v1`:

```json
{
  "schema": "scene_script_v1",
  "title": "Dark vs Shadow draft",
  "fps": 24,
  "cast": [
    { "id": "Dark", "slot": "A", "body": "adult_humanoid", "skin": "dark" },
    { "id": "Shadow", "slot": "B", "body": "adult_humanoid", "skin": "shadow" }
  ],
  "beats": [
    { "actor": "Dark", "action": "jabs", "target": "Shadow", "move_id": "move.strike.lead_jab_layer_v1" }
  ],
  "resolved": [
    { "move_id": "move.strike.lead_jab_layer_v1", "start_frame": 6, "end_frame": 29, "contact_frames": [16] }
  ]
}
```

A later LLM choreographer can fill `beats` (and optional `move_id`). The compiler only consumes that structure. The v1 matcher is `resolveBeats()` in `lib/matcher.js`. `window.StudioChoreographer.resolveBeats` overrides it when present.

Move clips are `move_clip_v1.0` and, when the library lands them, `move_clip_v1.1` (`scene_role`, `intent`, `phases`, `interaction_events`). Index entries may point at `.json` or `.json.gz`.

## Storage contract

Files are saved in Neco's Azure account, not in the public website:

| What | Location |
|---|---|
| Storage account | `stnecogoodestudio` (resource group `rg-necogoode-prod`, private, no public blob access) |
| Container | `studio` |
| Raw spoken/typed script | `input/<timestamp>_<slug>.json` |
| Resolved draft | `in_progress/<timestamp>_<slug>.json` |
| Approved for Unreal | `approved/<timestamp>_<slug>.json` |
| Unreal results | `renders/` |

SWA app settings (server only): `STUDIO_STORAGE_CONNECTION`, `STUDIO_CONTAINER=studio`.

Each script JSON includes `status`. Approved scripts start as `queued`. A laptop watcher (out of scope for v1) should:

1. List blobs under `approved/` whose `status` is `queued`.
2. Set `status` to `rendering`.
3. Render in Unreal from the resolved chain / library coordinates.
4. Write the video under `renders/` and set the approved script to `status: "done"` with `video_url`.

The Studio **renders** tab lists that prefix. `/api/studio/renders/<name>/sas` can mint a 15-minute read URL for a private render blob.

If the API is unreachable (local Vite), the page falls back to browser localStorage plus Export/Import JSON.

## Auth

- Role name: **`studio_owner`** (Azure custom roles allow letters, digits, and underscore only, so the hyphenated form `studio-owner` is not valid).
- GitHub login must stay enabled (`/.auth/login/github` is no longer blocked).
- Grant GitHub user `BackpackNecoG`:

```bash
az staticwebapp users invite \
  --name swa-necogoode-prod \
  --resource-group rg-necogoode-prod \
  --authentication-provider GitHub \
  --user-details BackpackNecoG \
  --domain www.necogoode.com \
  --roles studio_owner \
  --invitation-expiration-in-hours 168 \
  --query invitationUrl -o tsv
```

Open the returned invitation URL while signed into GitHub as `BackpackNecoG`. After that, `/animation/automate/` works on the phone.

## Future choreographer hook

The site already has `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_KEY`, `AZURE_OPENAI_DEPLOYMENT`, and `AZURE_OPENAI_API_VERSION`. A later `/api/studio/choreograph` function can turn free speech into beats. v1 returns 501 for that route and keeps matching deterministic.

## Deploy

Same path as the rest of necogoode.com:

- Frontend: Vite copies `web/public/` into `web/dist`.
- API: Azure Functions in `api/`.
- Host: Azure Static Web App `swa-necogoode-prod`, workflow `.github/workflows/azure-static-web-apps.yml`, branch `main`.

Local:

```bash
cd web && npm install && npm run dev
# open http://localhost:5173/animation/automate/
```

Local preview has no SWA auth gate. Persistence uses localStorage unless Functions are running with `STUDIO_DEV_OPEN=1`.
