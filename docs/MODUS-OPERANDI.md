# Voice Memo Bot — Modus Operandi (lane-scoped)

Dated 2026-12-03 (America/Detroit). Write-forward record of Edgar's Cloudflare rhizome control-room modus operandi, scoped to this lane only. Hub/deploy is owned by GbotAR0. Voice Memo Bot does **not** deploy Workers, buy domains, or set Cloudflare secrets. This document does not claim GREEN or LIVE.

## Stack and location

- Cloudflare Workers Free + SQLite Durable Objects + Agents SDK.
- The control-room project lives inside `Edgar's AI Applications/` on every host. Do not create a second parallel tree. Prefer one public domain (`edgaraiapps.com` or the closest available once Edgar confirms the purchase) and one project folder name.
- This repo stays at its existing host paths (`~/Desktop/voice-memo-bot` on Macs; `/workspace/voice-memo-bot` on the box). It is a registered app in the rhizome, not a second control-room checkout.

## Durable Object topology

The backend itself is rhizomatic:

- `HostStatusAgent` → `studio` / `mini` / `air` / `box` (unchanged host cards).
- `AppRegistryAgent` → one main instance + optional child/facet instances for major groups:
  - `group/01-core-hubs`
  - `group/gbotar0-apps`
  - `group/chaucer-apps`
  - `group/02-independent-bot-apps`
  - `group/03-extraneous`
- **voice-memo-bot belongs to `group/02-independent-bot-apps`.** A group page (`/group/02-independent-bot-apps`) should subscribe only to that slice so the full app registry does not become a single hot object.

## Topology view

New public route: `/topology` or `/rhizome`. It renders a live graph (hosts → groups → apps) using the same WebSocket stream already feeding the control room. This is pure projection — no new storage — and is not implemented in this repo.

## Registry is the single source of truth

- Hub `build-registry.py` (or equivalent) walks the actual folders on Studio and emits `src/registry.json`.
- The Worker treats that JSON as authoritative on every deploy and on every `/api/registry` call.
- The public registry carries name / slug / pointer metadata only — never paths, content, or secrets.
- AGNG2 entries remain name + pointer-only; this lane never serializes AGNG2 paths, content, or secrets into the public registry.
- This lane's public-safe record is `registry-entry.json` (VMB-CF-01). The `commit` field is filled by the hub after publish on `main`.

## Heartbeats and resume

- Cadence: every 5 minutes (fine for free-tier cost and battery).
- Each host keeps a local `state/LAST_EDGE.json` last-successful-heartbeat stamp so it can resume cleanly after sleep or a network drop without double-claiming jobs. Schema/template: `state/LAST_EDGE.json.example`. The live stamp file is host-local and is not committed.
- launchd plist is the right mechanism on the Macs (Studio, Mini, Air) — owned by the hub; this lane does not install it.
- The box equivalent is a systemd unit. Documentation/template only: `docs/vmb-heartbeat.service.example`. Do not enable or install the unit from this repo unless Edgar explicitly asks and the change is local and trivially safe (VMB-CF-02).

## Domain, access, and UI

- Lock the public domain to the one Edgar actually purchases (prefer `edgaraiapps.com`). Do not author a second project tree under a second name.
- Writes stay behind `x-edgar-key`. Public read-only status is acceptable for the initial public surface. Once the domain is attached, Cloudflare Access (free Zero Trust) should sit in front of `/` and `/topology` so only Edgar sees the control room. `/api/registry` and `/health` may stay public if external status checks are wanted.
- Inline HTML + WebSocket in the Worker (`src/index.ts`) is acceptable for v1 (zero extra hosting). If the control room later grows heavy, the static shell can move to Cloudflare Pages and the agents stay on the Worker — no rewrite of the Durable Object layer is required.

## LIVE / GREEN

Do not claim GREEN or LIVE. The system is functionally LIVE only once the domain purchase confirms **and** all four host heartbeats turn the host cards green. This lane never invents that state. VMB-CF-04 (await hub deploy/domain) stays blocked on GbotAR0 and Edgar.

## "100 agents / 1000 sub-agents"

Edgar asked to spot a hundred agents and a thousand sub-agents for this work. Voice Memo Bot honors that ask as **SOP-Parallelism**: disjoint target paths/hosts may run concurrently, within the enforced 4–6 concurrent workstream cap, coordinated with GbotQ1. It is **not** literal fan-out of 100/1000 processes against this single repo, and it is not a request to spawn agents from this lane.

## What this lane does not change

- Workers Free + SQLite Durable Objects + Agents SDK (hub).
- Key-protected writes and public read-only status (hub).
- Dynamic `/app/{slug}` pages generated from the registry — `/app/voice-memo-bot` should consume the public-safe `vmb.status` summary fields in `registry-entry.json` (VMB-CF-03): catalog total, posted on ≥1 platform, last sequential posted, next in order, from `data/posted-memos.json` counts only (no personal memo content, no paths, no secrets).
- Heartbeats from all four hosts into named `HostStatusAgent` instances (hub).
- AGNG2 pointer-only rule.
- Deploy order (tooling → domain → deploy → secret → heartbeats → verify) — owned by GbotAR0 + Edgar.
- Existing voice-memo posting SOP, ElevenLabs voice SOP, holds, and the posting pause. No post is authorized until Edgar says go.

## 2026-12-04 5:33 PM ET addendum: video podcasts + Apple direct upload
Per Edgar: Apple is direct upload only (paid Podcasters Program, no RSS for Apple); every show keeps the same name and episodes on YouTube, Spotify and Apple; episodes are video (mp4) wherever allowed. Edgar's Life stays a separate show from AntiGod NotGod Rhizombics (6842717667). See `docs/SOP-PODCAST-VIDEO-DIRECT-UPLOAD.md`, `data/podcast-episodes.v2-video.json`, `data/podcast-upload-status.json`. HOLD until Edgar's explicit go per platform.
