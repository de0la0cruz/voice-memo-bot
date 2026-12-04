# Voice Memo Bot — PLAYBOOK (play commands)

Read by `./run.exe` (`--list`, `--dry-run`, `<cmd>`). Commands mirror `playcard.json` (`gbotar0.playcard/v1`). Standing rules: `SOP.md`; voice engine: `docs/SOP-ELEVENLABS-VOICE.md`.

Owner commands: `VMB: status`, `VMB: post next [N]`, `VMB: voice <job>`.

## Play commands

53. `vmb.catalog.status` — Report total (2,312), posted (156), remaining (2,156), next (#159)
54. `vmb.holds.check` — Verify hold list (91, 99, 119 [SSN], plus unposted gaps 141, 155) before any render
55. `vmb.exclusions.scan` — Verify zero excluded people/nudity
56. `vmb.post.next` — Post next sequential memo across all clear platforms (YouTube routes via Edgar's Life podcast feed @Daidalos_Zeus, no standalone duplicates)
57. `vmb.post.nextN` — Post next N sequential memos with 10-post catch-up
58. `vmb.post.memo` — Post specific memo ID to missing platforms only
59. `vmb.backfill.check` — Check partial memos (16, 141, 155) for missing platforms
60. `vmb.ig.studio` — Route @pure_atheologist via Mac Studio Chrome
61. `vmb.ig.mini` — Route @edgar.dela.cruz via Mac Mini Chrome in parallel
62. `vmb.caption.format` — Apply platform rules (et cetera IG/Truth; threads Threads/Bluesky)
63. `vmb.ratelimit.pause` — Pause warned platform and archive remaining queue
64. `vmb.ratelimit.ramp` — Resume at 10/day for 6 days after lift
65. `vmb.batch.cooldown` — Enforce 8-hour break after 200-memo batch
66. `vmb.ledger.append` — Run live pre-check first, then append verified live URLs to data/posted-memos.json
67. `vmb.rundown.emit` — Report ONLY once live on all 8 (or non-limited) platforms
68. `vmb.repo.sync` — Commit/push voice-memo-bot and verify Studio/Mini/box parity
201. `vmb.voice.config` — Print the ElevenLabs AI Creator voice defaults (python3 scripts/vmb.py voice); generated voiceover = ElevenLabs via Chrome, female/male FR/EN as specified; memos keep Edgar's original voice
202. `vmb.voice.check` — Gate: confirm a generated voiceover job specifies gender+language (ask if not) and is not a voice memo being re-voiced without Edgar's explicit ask

## Rules in force
- Write-forward only; never post by itself; LIVE only via the engine gate.
- Generated voiceover = ElevenLabs AI Creator via Chrome (female/male, French/English as specified); voice memos keep Edgar's original voice (2026-12-03).

## Cloudflare rhizome MO pointer (2026-12-03)
Lane-scoped MO for the Cloudflare rhizome control room: `docs/MODUS-OPERANDI.md`, SOP §9, `MASTER-TASK-LIST.md` (VMB-CF-01…04), public-safe `registry-entry.json`. Hub command IDs for the voice commands are **109** (`vmb.voice.config`) and **110** (`vmb.voice.check`); the 201/202 lines above are the earlier local numbering and are preserved write-forward. This lane does not deploy Workers, buy domains, or set Cloudflare secrets, and does not claim GREEN or LIVE.


## YouTube manual-upload plan (2026-12-03)
111. `vmb.yt.upload-plan` — Emit the next N Edgar's Life YouTube Studio manual-upload checklist rows (`python3 scripts/yt_upload_plan.py`; does not upload). SOP: `docs/SOP-YOUTUBE-MANUAL-UPLOAD.md`. Do not post until the website is done.
