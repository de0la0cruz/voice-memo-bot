# Voice Memo Bot — Master Task List

Dated 2026-12-03 (America/Detroit). Write-forward lane list. This document does not claim GREEN or LIVE and does not authorize posting.

## Cloudflare rhizome control room (2026-12-03)

| ID | Task | Status | Notes |
|---|---|---|---|
| VMB-CF-01 | Publish public-safe `registry-entry.json` (name, slug, group `group/02-independent-bot-apps`, repo URL, playcard ids 53–68 / 109 / 110, pointer metadata, ledger-derived status counts only) | Open (draft in tree; hub ingest pending) | `commit` field is filled by GbotAR0 after this lands on `main`. Never put paths, memo content, or secrets in the public registry. |
| VMB-CF-02 | Document box heartbeat systemd unit + `state/LAST_EDGE.json` schema (template only) | Open (templates in tree; service not installed) | See `docs/vmb-heartbeat.service.example` and `state/LAST_EDGE.json.example`. Do not enable systemd or launchd from this lane unless Edgar explicitly asks and the change is local and trivially safe. Cadence: 5 minutes. |
| VMB-CF-03 | Expose `vmb.status` summary fields for the hub `/app/voice-memo-bot` page | Open (fields drafted in `registry-entry.json`; page wiring blocked on hub) | Counts from `data/posted-memos.json` only: catalog total, posted on ≥1 platform, last sequential posted, next in order. No personal content, no paths. |
| VMB-CF-04 | Await hub deploy and domain confirmation | Blocked on GbotAR0 + Edgar | Domain prefer `edgaraiapps.com` (one domain, one project folder). LIVE only once the domain is confirmed and all four host heartbeats report. This lane never invents LIVE. |

## Existing open items (unchanged; still blocked or pending Edgar)

| ID | Task | Status | Notes |
|---|---|---|---|
| VMB-EL-01 | Edgar's Life — Spotify for Podcasters / Apple Podcasts Connect submission | Pending codes | Earlier Spotify 8-digit codes expired after the submit page reset; do not request a fresh code until Edgar is present and asks. |
| VMB-EL-02 | YouTube podcast publish for Edgar's Life (after processing) | Pending | YouTube posting remains STOP in the engine; no publish until Edgar says go and processing is complete. |
| VMB-BS-01 | Bluesky ledger append for memo 1 (1 vs 171 / 57 vs 58 discrepancy) | Open | Memo 1 ("The Metrics Of Brené Brown") has a POSTED_BROKEN Bluesky post from early Nov 24 hand-posts; repo ledger still lists it queued. Do not repost. Append a corrected ledger row rather than editing. |
| VMB-MN-01 | Mini packs for memo 159+ | Blocked / pending | Next in-order memo is 159 "Discourse on western civilization". Respect the Mini 5 GB free floor; lean only. No pack/post until Edgar lifts the Nov 26 pause and disk headroom is confirmed. |
| VMB-SI-01 | Facebook and Truth Social sign-ins | Blocked on Edgar | Facebook Advanced Protection STOP; Truth Social sign-in needed. Do not start a sign-in in a group chat or hand over a host for someone else to finish. |

## Standing rules for this list

- Write-forward only: zero deletions, no overwrite of existing content, no force-push.
- Never touch `AG_NG_GITHUB_TOKEN`, Claude credentials, or Cloudflare secrets from this lane.
- Do not touch `ledger/cosmos_chain.jsonl` from this lane (GbotAR0 appends ledger blocks).
- SOP-Parallelism (disjoint repos/hosts, 4–6 concurrent workstream cap) honors Edgar's "100 agents / 1000 sub-agents" ask without literal fan-out on this repo.

## Update 2026-12-05 10:40 AM ET (append-only; earlier rows above left as written)

| ID | New status | Evidence |
|---|---|---|
| VMB-BS-01 | Done: correction row appended | `data/vm-posting-audit.jsonl` event `ledger_correction` (memo 1 Bluesky = POSTED_BROKEN, URL recorded, do not repost). |
| VMB-MN-01 | Pause lifted by Edgar | `data/vm-posting-audit.jsonl` first row: "Edgar GO 7:59 PM: resume from memo 109 onward on all platforms" (2026-12-04). Posting has since reached memo 172 to 173. Mini 5 GB disk floor still to be checked on the Mini itself. |
| VMB-SI-01 | Still blocked on Edgar, wider than before | 2026-12-05 6:49 AM blocker: Chrome Profile 1 is signed out of Facebook, X and Truth Social; posting of 172/173+ on those is paused until Edgar signs back in. |
| VMB-EL-02 | Still waiting on Edgar's go | YouTube publish stays STOP until Edgar says go. |
| VMB-CF-01 to CF-04 | Unchanged | Hub ingest, heartbeat install and domain confirmation still wait on GbotAR0 and Edgar. |

## Update 2026-12-07 1:20 PM ET (append-only; earlier rows above left as written)

| ID | Task | Status | Evidence |
|---|---|---|---|
| VMB-RUN-21-50 | Post rounds 21–50: X, Facebook, Instagram @pure_atheologist and YouTube, one memo each per round, each post passing the five checks (SOP §13) | In progress. Rounds 21–29 are done: 36 posts, all PASS. Rounds 30–50 are next. | Results ledger rows marked "round N; … PASS"; `data/vm-photo-ledger.jsonl` (0 repeats). |
| VMB-PH-02 | Widen the fresh-photo pool so rounds 30–50 can post | Done. Edgar approved it 2026-12-07. Rounds 29–50 are planned. | SOP §13: 30 near-miss photos looked at and approved; 1,186 figure artworks re-screened; shortest side 720 px. Two widened artworks were rejected at full size. |
| VMB-YT-03 | YouTube descriptions over 5,000 characters lost their date line | Fixed 2026-12-07. Only the body is cut; "Voice memo, <date>." is kept. | Memo 200 is live with its date. |
| VMB-IG-02 | Instagram @edgar.dela.cruz posting | Blocked on Edgar, who must sign in. Agents never type passwords. | — |
| VMB-YT-174 | YouTube 174 draft that reused a picture | Stays an unpublished draft. Agents never delete it. | SOP §11. |

## Voice Memos critical path · December 10, 2026

Resume by filling gaps in existing memos. Memo 1, *The Metrics Of Brené Brown*, is first. The current selection window contains 25 memos. Twenty-one passed the transcript screen, and memos 12, 21, 22, and 23 are on hold.

| Work | Current state |
|---|---|
| Reconcile Spotify before another upload | All 155 memo numbers and episode IDs in the publisher receipts matched videos marked Published in the Edgar’s Life creator dashboard. The main podcast ledger now includes all 155. Episodes 1–155 span memo numbers 1–254. |
| Prepare Apple audio | The Studio has 21 full-length MP3s in the private Apple direct-upload folder. The files passed full decoding and match the SHA-256 values in the selection-window manifest. |
| Prepare the first YouTube Short | Memo 1 has a local 1080 × 1920, 3:00 export from the opening of the catalog recording, with timed captions and a full dated description. The separate YouTube podcast video already has a receipt. |
| Resume publishing | Apple Podcasts Connect requested sign-in in Edgar’s Chrome profile today. The assigned posting session still needs approval for the audio-only Apple update and a verified Shorts upload route. The live posting check for memo 1 still blocks on Apple and Shorts after the Spotify reconciliation. |
| Preserve existing posts | Memo 1 already has two Bluesky posts with unavailable video streams. The existing decision holds both against reposting. Spotify lists 2:59 for memo 1. The catalog recording runs 3:18.677, and the older local feed cut omits closing speech. The full recording supplied the Apple MP3 and the Short excerpt. |

Latest posting receipts include X 239, Facebook 256, Instagram @pure_atheologist 235, Bluesky 246, Truth Social 171, and regular YouTube 233. These are per-account checkpoints. Some higher-numbered memos were published out of sequence.

[Podcast receipts](data/podcast-upload-status.json) · [Posting decisions](docs/protocol/EDGAR-DECISIONS.md) · [Posting audit](data/vm-posting-audit.jsonl)
