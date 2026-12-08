# Voice Memo Bot (`voice-memo-bot`)

Dedicated lane/app for Edgar de la Cruz's voice-memo posting workflow, split out of the main GbotAR0 chat (GAR-72, live call 2026-12-03 7:58 AM ET, America/Detroit).

It is a **thin, lean wrapper**: it holds the rules, the verified posted ledger, the next queue and a pre-flight guard. The canonical posting engine stays **AGNG Posting** (`~/Desktop/AGNG-Posting/` on the Mac Studio = master, Mac Mini = X / IG / Threads lanes). No video or audio media lives in this repo.

## Where it lives (write-forward mirrors)
| Host | Path | Role |
|---|---|---|
| Mac Studio `46e57831` | `~/Desktop/voice-memo-bot` | canonical |
| Box | `/workspace/voice-memo-bot` | mirror |
| MacBook Air `9a4a92f7` | `~/Desktop/voice-memo-bot` | mirror |
| Mac Mini `ec55850d` | `~/Desktop/voice-memo-bot` | lean mirror (code + manifests only, < 5 MB) |
| GitHub | `de0la0cruz/voice-memo-bot` (private), branch `main` | tree |

Linked to GbotAR0 through `GbotAR0/apps/voice-memo-bot-link.json` (no shared git history; AGNG2 history is never merged in).

## Status at seed time (verified, see `data/POSTED-MEMOS.md`)
- Catalog: **2,312** voice memos (`data/ARCHIVE_CATALOG.csv`).
- Live on at least one platform: **157** memos. Never posted anywhere: **2,155**.
- Last in-order memo posted: **158** "Traffic and freedom" (Nov 26, 2026). Early out-of-order posts: 195, 252, 254.
- **Next to post: memo 159** "Discourse on western civilization". Queue: `data/next-queue.json` (2,151 memos; holds 91/99 and unposted gaps 141/155 kept aside for Edgar).
- Ledger freshness: newest POSTED receipt in any ledger is Nov 26, 2026, 3:51 PM ET; nothing newer found on Studio, Mini or box at the Dec 3 audit.

## Commands (`scripts/vmb.py`, Python 3 stdlib only)
```
python3 scripts/vmb.py status                 # ledger summary
python3 scripts/vmb.py next [N]               # next N memos in strict order
python3 scripts/vmb.py preflight <memo#> [platform...]   # refuse anything already posted / held
python3 scripts/vmb.py plan "AGNG app: post next 10"     # parse a playable command into a checked plan
python3 scripts/vmb.py verify                 # check SHA256SUMS
```
Playable commands Edgar uses: `AGNG app: post next`, `post next N`, `post <memo#>`, `post the 200 memos`. `vmb.py plan` turns them into a pre-flighted plan and hands it to the AGNG Posting engine (`app.py --dryrun …`, then LIVE only through the engine's own `state/control/LIVE` gate). This repo never posts by itself.

See `SOP.md` for every standing rule.

## Voice engine (2026-12-03)
Generated video/podcast voiceover = **ElevenLabs AI Creator via Chrome** (female/male, French/English as specified); Edgar's voice memos keep his original recording. See `docs/SOP-ELEVENLABS-VOICE.md`, `data/voice-config.json`, `python3 scripts/vmb.py voice`. Play commands: `./run.exe --list` (see `PLAYBOOK.md`, `playcard.json`).


## WRITE_FORWARD — ElevenLabs narration v1.0.0 (2026-12-03)

All new video/podcast narration follows [the versioned Chrome playbook](docs/NARRATION_POLICY.v1.md).
Use ElevenLabs through **Google Chrome**, natural synthetic AI female/male voices,
French or English as requested; **both female and male for each two-voice episode**.
Creator subscription is **user-reported** until the main agent checks the existing UI;
quota remains unknown until observed. Optional API disabled, no API engine claimed,
no unapproved/local voice substitution, purchases, or cloned-human claims.

Record actual provider, voice IDs/names, language, model/version/settings (explicit
unknowns allowed only where unavailable), script SHA-256, output audio SHA-256,
consent/AI disclosure, quota observation and generation evidence. A specification is
not generation. This supersedes earlier future-narration local/free TTS defaults;
other local planning tools retain their roles. Existing approved French Anna + Richie
Tekan cuts and all earlier approved assets remain valid, untouched and not rerendered.

Mini adoption here is **guidance/config only**, not verified engine enforcement or
four-host deployment. See `docs/narration-policy.v1.json` at this tree root. Main agent
retains browser/publication ownership. No publication ledger, receipt, account-status,
current pointer, running service, active media or queue is changed by this amendment.


## WRITE_FORWARD — Cloudflare rhizome MO + public repo note (2026-12-03)

The GitHub row in the host table above still says `(private)` as originally written; **the `de0la0cruz/voice-memo-bot` repo is public as of 2026-12-03** (`playcard.json` already records `"visibility": "public"`). That wording is left in place write-forward; this note supersedes it.

Lane-scoped modus operandi for Edgar's Cloudflare rhizome control room (2026-12-03): `docs/MODUS-OPERANDI.md`, SOP §9, `MASTER-TASK-LIST.md`, and public-safe `registry-entry.json` (group `group/02-independent-bot-apps`). Voice Memo Bot does not deploy Workers, buy domains, or set Cloudflare secrets. Do not claim GREEN or LIVE.

## WRITE_FORWARD: Ollama play file (2026-12-04)

`ollama-plays.json` at the tree root lists the read-only plays that local Ollama (`qwen3-coder:30b`) may choose from: `status`, `next` and `vmb.yt.upload-plan` (play 111). The runner sends Ollama these docs and that allowlist, accepts only an exact `cmd` match, and executes it. The runners are `scripts/ollama_run_play.sh` for play 111 and the generic sandboxed `ollama_run_app.sh` from the 2026-12-04 all-apps Ollama audit. The stock `run.exe` is still plan-only: it prints Ollama's plan and runs nothing. No play posts, uploads, sends or signs in. Nothing here is GREEN or LIVE.

## WRITE_FORWARD: posting backlog across every series (2026-12-06)
Everything still to post on this host's records: the Rhizome originals, Passage Studies 69, Teatro Lluvia, Wes Zissou 100, Aphorism Reel, the Rhizombics, Edgar's Life and Weekly AI Updates podcasts, and the voice memos per account. See `docs/POSTING-BACKLOG-2026-12-06.md` (read-only snapshot; recheck each account before posting).

## WRITE_FORWARD: Teatro Lluvia posted (2026-12-07)
Teatro Lluvia now has its own app, `teatro-lluvia`, listed in APPS-REGISTRY with a private repo. That app holds the authoritative state and the how-to (`README.md`) and the receipts (`data/receipts.jsonl`). Look there, not here.
- One driver per account. The Air posts to X, Facebook AntiGod NotGod and Instagram @pure_atheologist. The Mac mini posts to Bluesky, YouTube and Instagram @edgar.dela.cruz.
- As of 2026-12-07 at ~1:45 PM ET:
  - Bluesky and YouTube are 10/10.
  - The Air's three accounts are verified through 09. Chapter 10 must be reconciled on each profile before any new post.
  - Instagram @edgar.dela.cruz is 0/10, waiting for Edgar's sign-in on the mini.
- The backlog row in `docs/POSTING-BACKLOG-2026-12-06.md` has a dated update line.
- Update, ~2:40 PM ET:
  - Instagram @pure_atheologist already had all ten chapters from a Nov 27 release, still live. Today's 01–09 there are second copies; none have been removed (Edgar's call).
  - Edgar moved the Air's three accounts to the Mac mini, which now owns chapter 10 on X and Facebook.

## WRITE_FORWARD: Passage Studies 69 narrated release kit (2026-12-06)
Edgar's request to post Passage Studies 69 to nine destinations with ElevenLabs narration, Collage-album animation and transcript captions: kit, spec and queue in `series/passage-studies-69/` (built by `scripts/passage_studies_kit.py`). Not yet rendered or posted; see that README's Status.
Later the same day Edgar switched narration for 002–069 from ElevenLabs to ChatGPT Read Aloud (001 stays ElevenLabs); voices and method are in the series README.
