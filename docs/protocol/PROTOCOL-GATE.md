# Protocol gate — how it is wired (2026-12-09)

Enforces **Edgar's Posting Protocol Ruling** (Layer 1 only) before every voice-memo dispatch. Never posts.

- Ruling + machine copy: `voice-memo-bot/docs/protocol/Edgars-Posting-Protocol-Ruling.md`, `posting_protocol.json` (v1.0.0, sealed to the Layer 1 sha256).
- Gate: `voice-memo-bot/scripts/protocol_gate.py` → PASS / BLOCK with reasons. Log: `data/protocol-gate.jsonl`. Live status: `data/PROTOCOL_STATUS.json`.
- Hooks (additive; originals kept as `_*_unguarded`, backups `*.bak-20261209`):
  - `voice-memo-bot/scripts/preflight.py` → `check()` wrapped; also covers `vmb.py preflight` and `vmb.py plan`.
  - `AGNG-Posting/agng_dispatch.py` → `prepare()` wrapped (BLOCK = `WAIT: PROTOCOL_GATE …` blocker: tick skips the platform without writing a STOP file; `--dryrun` shows it) and `run_live()` wrapped (final re-check right before any real post).
  - Dashboard: `AGNG-Posting/app.py` adds `protocol` to `/api` state; header badge `#protocolbadge` in `static/index.html` + `static/app.js`.
- Hand-driven lanes (Chrome/AppleScript runs from `~/tmp/vm-posts/vmb*`): run `python3 ~/Desktop/voice-memo-bot/scripts/protocol_gate.py check <memo> --platform <platform>` before every post; post only on exit code 0 (PASS).
- Fails closed: missing/edited Layer 1, unreadable protocol, or any gate error = BLOCK. `--assume-routes` is a dry-run-only simulation and is refused on `--live-check`.
- Re-seal (after the verbatim transcript is inserted): recompute the Layer 1 sha256, bump `version`, update `ruling_layer1_sha256` in `posting_protocol.json`, log the change.
