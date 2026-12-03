# Voice Memo Bot — CONTEXT-FORK (VMB edition, cross-verified)

Compiled: Thu Dec 3, 2026, ~8:20 AM ET (America/Detroit) by the Voice Memo Bot executor (Grok Bot), write-forward only.
Nothing was posted, deleted, overwritten, or cleared. No STOP file touched. `AG_NG_GITHUB_TOKEN` not touched.
Companion (kept untouched, appended verbatim as Appendix A): `/workspace/voice-memo-bot-staging/CONTEXT-FORK-COMPILED.md` (GbotAR0 Stream B, 21,532 bytes) and `context-fork-summary.json`.
Status words: nothing here is GREEN/LIVE unless a permalink + observed playback is cited. Everything below is "ledger-recorded" as of the sources named.

---

## 0. TL;DR (read this first)
- Catalog **2,312** memos. **156 countably posted** (live on X and/or IG @pure_atheologist); **157** live on ≥1 platform (memo 16 is Facebook-only). **2,155** never posted anywhere; **2,156** not countably posted.
- Last in-order memo: **158** "Traffic and freedom", Thu Nov 26, 2026, 3:44–3:51 PM ET (IG pure 2:08 PM ET). **Resume at 159** "Discourse on western civilization" (strict catalog order; skip 195/252/254 when reached).
- Batch 1: **156/200** (44 left to cap). Nothing has posted since Nov 26, 3:51 PM ET.
- **Posting is currently blocked/paused** (section 3): Edgar's Nov 26 pause, the Rhizome-first gate (Rhizome ~25/100), Facebook Advanced-Protection STOP, IG @edgar.dela.cruz STOP, Bluesky daily-video limit, YouTube STOP, Truth sign-in, Mini disk below the 5 GB floor.
- **No go-ahead to post has been given** in this chat chain. Relay instruction (8:06 AM ET): do NOT post until Edgar says go.

---

## 1. Canonical repo, mirrors, rhizomic link, modes
| Item | Value |
|---|---|
| GitHub (private) | https://github.com/de0la0cruz/voice-memo-bot, branch `main`, commit `86e55cb` ("seed app (GAR-72) ..."), clean tree, up to date with origin |
| Slug / agent id | `voice-memo-bot` / `8a01d3ab-2b17-4fbc-bd04-e197024fc3b4` |
| Mac Studio `46e57831` | `~/Desktop/voice-memo-bot` — primary/canonical |
| Linux box | `/workspace/voice-memo-bot` — canonical-mirror (link.json) / mirror (README) |
| MacBook Air `9a4a92f7` | `~/Desktop/voice-memo-bot` — mirror |
| Mac Mini `ec55850d` | `~/Desktop/voice-memo-bot` — lean mirror (code + manifests only, <5 MB) |
| Rhizomic link (GAR-74, linked Dec 3, 8:04 AM ET) | `/workspace/GbotAR0/apps/voice-memo-bot-link.json`, `/workspace/GbotAR0/apps/INDEX.md`; hub https://github.com/de0la0cruz/GbotAR0.git. Separate git tree: no subtree, no submodule, no vendored files, no shared `.git`. `apps/registry.json` does NOT list it (link only). |
| Engine (canonical poster) | AGNG Posting app, `~/Desktop/AGNG-Posting/` on Studio (master) and Mini; saved copies box `/workspace/agng-posting-app/current`, Studio/Mini/Air `~/AGNG-Posting-App/current` |

Repo files (verified): `.gitignore README.md SOP.md SHA256SUMS`; `data/{ARCHIVE_CATALOG.csv,POSTED-MEMOS.md,next-queue.json,posted-memos.json}`; `docs/engine-sop/{HELP,PARALLEL_FEED_FROM_109,PHOTO_POOL,SCHEDULE_RULES,SOP_CURRENT}.md`, `platforms.json`, `sop/1-X.md…8-Truth-Social.md`; `scripts/{vmb.py,preflight.py,make_sums.sh}` (+ `__pycache__`, git-ignored). `python3 scripts/vmb.py verify` → **SHA256SUMS OK** (checked 8:2x AM ET). **`CONTEXT-FORK.md` does not exist yet** in the repo; this document is its source.
Known tidy-up: SHA256SUMS lists the `__pycache__/preflight.cpython-313.pyc` file although `.gitignore` excludes `__pycache__/` (harmless; note for the next SUMS regeneration — append-only, new commit).
**Modes:** write-forward only (never delete/overwrite; append new rows/commits; back up before any edit as `*.bak-<reason>-<ts>`; no force-push); maximum rigor (a post counts only with a permalink and verified playback; every mirror SHA-256 verified).
**Credentials:** never touch `AG_NG_GITHUB_TOKEN`; never type passwords; never extract cookies/session tokens; never write to iCloud from a posting lane; credentials only via Keychain/vault (Truth: `vault_6194011`, secure fill only if a session drops). As of Dec 2 the bot may do platform sign-in using existing Chrome/Safari sessions (Studio, Mini, Air, box) and Keychain; ping Edgar only for 2FA / sign-ins it cannot complete. Instagram sign-in is Edgar's own via "Continue with Facebook".

---

## 2. Verified numbers (cross-checked three ways)
Sources compared: repo `data/posted-memos.json` (generated Dec 3 ~8:05 AM ET), GbotAR0 `CONTEXT-FORK-COMPILED.md` (Stream B, merge of box+Studio+Mini ledgers), box `/workspace/voice-memo-posts/posted.jsonl` (865 rows).

| Fact | Value | Check |
|---|---|---|
| Catalog | 2,312 (2016-10-19 → 2026-11-24); `ARCHIVE_CATALOG.csv` 2,312 rows + header; `ALL_VOICE_MEMOS.txt` header "ALL 2312" | agrees across all |
| Transcript statuses | DONE 2,294 · DONE_TRANSCRIBED_FINAL_BUILD 1 · SKIPPED_NO_SPEECH 9 · UNRECOVERABLE 8 (compiled Nov 26, 4:27 AM ET) | milestones file header |
| Live on ≥1 platform | 157 | ledger = compiled |
| Countable (X or IG pure) | 156 = batch-1 counter | ledger recomputed = 156; matches app `batch1.count 156` |
| Posted set | positions 1–158 except 16, 91, 99, 141, 155, plus early 195, 252, 254 (+16 on FB only) | I recomputed the set from the ledger: exact match |
| Never posted anywhere | 2,155 (= 2,312 − 157) | |
| Not countably posted | 2,156 (= 2,155 + memo 16) | compiled figure; consistent |
| Last in-order | 158 (Nov 26, 2026, 3:44–3:51 PM ET; newest receipt = Mini results.jsonl vm158 Truth, 3:51 PM ET) | |
| Next | 159 | |
| Queue (`data/next-queue.json`) | 2,151 entries, 159 → 2312, excludes 195/252/254; plus `gap_backlog_needs_owner_decision` = [141, 155]; 91/99/119/16 not in queue | verified |
| Batch 1 engine counter | cap 200, count 156, run_start 134, run_count 26, run_size 200, last_post_ts 2026-11-26T19:13:21Z = 2:13 PM ET | |
| Owner holds (`vm_holds`) | **91, 99, 119** | Studio+Mini `settings.json` (per compiled) |
| `vm_include` | **[16, 136]** (not 16/91/136) | settings.json |
| Never packed | **141, 155** ("FAIL … QFAIL repetition loop", Nov 25, 11:02 / 11:38 AM ET) | Studio `pack-more/logs/pack.log` |
| Early out-of-order | 195, 252, 254 | |
| Live on all 8 platforms | 0 | |

### Per-platform posted counts (voice memos)
| Platform | Posted (compiled, authoritative) | Repo ledger | Owed in 1–158 (excl. 16/91/99/141/155) |
|---|---|---|---|
| X @pornotheologist | 156 | **155** | 0 |
| Facebook AntiGod NotGod | 137 (incl. 16) | 137 | 20: 137–140, 142–154, 156–158 |
| Instagram @pure_atheologist | 156 | 156 | 0 |
| Instagram @edgar.dela.cruz | 127 | 127 | 29: 114, 115, 119, 131–140, 142–154, 156–158 |
| Threads @pure_atheologist | 151 | 151 | 4: 109, 119 (SSN skip), 130, 131 |
| Bluesky edgarinthemoment.bsky.social | 58 (through 122) | **57** | 95 (46, 54–90, 92–98, 100–115, 123–140, 142–154, 156–158) |
| Truth Social @daidalos | 85 (through 158) | 85 | 68: 45–90, 92–98, 100–106, 108–115 |
| YouTube @Daidalos_Zeus | 0 | 0 | all 153 |
Six platforms complete (X, FB, both IGs, Threads, Truth): 57 memos. X+FB+both IGs: 127.
Studio app `state.json` (generated Nov 26, 2:18 PM ET) is older: X 145, FB 137, IG pure 156, IG edgar 127, Threads 141, Bluesky 57, Truth 75, YouTube 0.

### Findings from cross-check (corrections / flags — numbers not invented)
1. **X 156 vs 155 and Bluesky 58 vs 57.** Both differ by exactly memo 1 ("The Metrics Of Brené Brown"). Compiled counts the early vm001/vm002 hand-posts (X and Bluesky, Nov 24); the repo ledger marks memo 1 X "skipped (before lane start 16)" and Bluesky "queued". `posted.jsonl` says Bluesky POSTED rows cover 58 distinct positions, and compiled §1b says Bluesky #1 is "POSTED_BROKEN; don't duplicate until Edgar deletes it". **Treat memo 1 as: X post exists (vm002-verbatim re-post, https://x.com/pornotheologist/status/2125391257279099146), Bluesky post exists but broken (https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n33wqhoxdl26). Do NOT repost either.** Repo ledger should be amended by appending a corrected row (write-forward), not by editing.
2. **Naming ambiguity vm001/vm002:** `VOICE_MEMO_POSTS.2026-11-24.txt` labels "vm002 — The Metrics of Brené Brown (TRUE FIRST MEMO)" and "vm001 — I-75 N 2 (posted out of order; skip later)". Catalog position 1 is "The Metrics Of Brené Brown", position 2 is "The Paradox Of Number". "I-75" is not a canon memo. Resolve by catalog position, not by those early labels.
3. **GAR-21 "115/200" is a stale snapshot, not an error.** GbotAR0 reported "Voice memos. 115 of 200 posted" on Nov 25, ~9:03–9:06 PM ET (transcript positions 182964 / 182983). Both apps later reached 156/200 (box `memo-report-state.txt` showed 144/200 at 11:54 AM ET Nov 26). Use 156.
4. **Repo SOP.md/README staleness (append corrections, do not rewrite):**
   - SOP.md §1 says 16 "owner-skipped … stays held"; settings now have `vm_include [16, 136]` (16 re-included; only on Facebook).
   - SOP.md §5 / README say "after batch 1 a six-day break"; compiled says Edgar restored the post-batch pause to **8 hours** (Nov 26 ~11:46 PM ET). Engine settings still hold `batch1_done_break_days: 6`, `batch_break_hours 8`. **Open decision for Edgar.**
   - Repo `docs/engine-sop/HELP.md` / `SCHEDULE_RULES.md` / `sop/3-,4-` describe older host routing (IG pure on Mini, edgar on Studio; FB on Studio). Current `platforms.json` + SOP_CURRENT: IG pure → Studio, IG edgar → Mini (moved Nov 26, 9:05 AM ET, t3602u); Facebook host listed as Mini in `platforms.json` ("Mini Chrome via the app, formerly Studio"). Follow `platforms.json`.
   - `SCHEDULE_RULES.md` says Truth Social "listed but disabled" and per-memo order puts Bluesky/YouTube before Threads; SOP_CURRENT (Nov 26) is the later authority: order X, FB, IG pure, IG edgar, Threads, Bluesky, Truth, YouTube.
5. **SAFETY FLAG — memo 119.** Compiled §1b: the video "visibly exposed a full SSN". It is live on X, Facebook, IG @pure_atheologist, Bluesky, Truth. Repo SOP says only "do not post further". **Whether to take those five posts down is Edgar's decision** (deleting is irreversible/external; not done, not authorized). Recommend surfacing to Edgar at the go-ahead.
6. **Mini free disk:** compiled says 1.7 GiB (8:03 AM ET); relay said ~647 MiB; earlier relay said 860 MiB. Either way below 5 GB floor. Box `/workspace` has 36 GB free (not the Mini). Remeasure on the Mini before use.
7. Mini→Studio sync loop (`codex/sync_mini_done.sh`, 192.168.1.21:18765) failing: LAN/Tailscale path down (as of 8:03 AM ET Dec 3; Tailscale offline noted Dec 2).
8. Transcript search limits: `SearchTranscripts` covers only the newest 2,000 messages of the GbotAR0 chat (for example Nov 9–11 Daniel-voice messages were reachable only via date filters). Older instruction text should be re-searched with `after`/`before` filters if a rule is disputed.

---

## 3. Why nothing is posting now (blockers; verified in compiled doc §2)
1. **Owner pause**, Thu Nov 26 ~2:41 PM ET: Edgar paused voice-memo posting until he has more tokens; remaining work offloaded to handoff packs.
2. **Rhizome-first gate**: both apps `rhizome_first: true`, `memos_after_rhizome: true`; Rhizome counts X 25, FB 25, IG pure 25, IG edgar 12, Threads 25, Bluesky 25, YouTube 1, Truth 0 (of 100). Voice memos wait for Rhizome 100/100 unless Edgar changes it.
3. **Facebook STOP**: since Nov 26, 10:28 AM ET vm137 → "Your account requires stronger security" (Advanced Protection); Edgar must finish setup.
4. **IG @edgar.dela.cruz** STOP/disabled: auto-stopped Nov 26, 2:16 PM ET (vm131 BLOCKED_PREP, video file missing).
5. **Bluesky**: STOP + `daily_vid_limit_exceeded`; Nov 27 check HTTP 401 `canUpload=false`; no reset time — recheck real quota once.
6. **YouTube**: STOP; daily limit hit Nov 25; check quota and exact-title duplicates first. Never click Verify.
7. **Truth Social**: Studio app route disabled; Nov 27 browser showed Sign In. Verify live profile before posting.
8. **Mini disk** below 5 GB floor (ENOSPC logged Dec 2, 12:32–12:46 PM ET). Mini lanes must not post until ≥5 GB free.
Dispatchers: Studio (Dec 1, 12:36 AM ET) and Mini (Dec 2, 12:32 PM ET) both "Nothing eligible right now".

---

## 4. Standing SOP (all rules; sources: repo SOP.md, engine-sop docs, compiled §3, GbotAR0 chat)
### 4a. Order, scope, batches, pacing
- Canon order = Voice Memos app / `ARCHIVE_CATALOG.csv` positions, oldest first; strict sequential since Nov 25 ~7:08 PM ET (t3482u). No random picks. Held/skipped numbers don't count. Second source: iCloud REGEX VOICE MEMOS CANON SOURCE (usable and verbatim only).
- Resume from the last in-order posted memo only (158 → 159). Never repost a memo to a platform that already has it (dedupe vs `posted.jsonl`, `driver_done.txt`, app `claims.jsonl`/`results.jsonl`; `scripts/preflight.py` refuses). Check any uncertain upload before retrying.
- A batch = 100 actually-posted memos (t3139u); no clock cutoff (t3116u). **Batch 1 = 200 memos** (voice call Nov 25, 10:55 AM ET); engine setting `vm_batch_cap 200`, `batch_start_memo 134`, `batch_run_size 200`; `batch_break_after_posts 100`, `batch_break_hours 8`. After batch 1 a break: 8 h (restored Nov 26 ~11:46 PM ET) vs engine's `batch1_done_break_days 6` — see §2 finding 4.
- During each 8-hour pause: Threads cross-posting of old X posts (100/day) and backlog posting resume on Mini Chrome; stop and free Chrome before the next batch.
- Every 10 memos: reconcile (`reconcile_gate.py`); gating set X, FB, IG pure, IG edgar (Threads, Bluesky, Truth, YouTube reported, not gating); no platform drifts >10 memos behind unless STOPped; write `CATCHUP_CHECK.md` (10 numbers, per-platform missing list, whether posting may continue).
- Per-platform minimum intervals (min): X 8, FB 8, Threads 8, IG pure 10, IG edgar 10, YouTube 10, Bluesky 2; dispatch tick 20 s.
- **Rate limit / warning / block / verification prompt (voice calls Nov 25, 10:56 AM and 2:54 PM ET): stop that platform, break its run, archive its backlog; never retry into a block. After the limit lifts: 10 videos/day for 6 days, then full speed.**
- The 100-posts-then-8-hour cadence applies to Bluesky too (Nov 25, 9:44 AM ET). Truth Social 5,000-post backlog starts with the voice-memo posts (Nov 25 ~2:06 PM ET).
- AGNG collage batch (context): 1,001 collage videos, **no daily caps**, one every 10 min (Nov 11; restart 6:10 AM ET Dec 3 per GbotAR0 queue); pause only a platform that warns/blocks. This is a different lane from voice memos.

### 4b. Playable commands (app)
- `AGNG app: post next` → next 1 memo in send-log order to all active platforms, then per-platform rundown with links (t3593u).
- `AGNG app: post next N` → next N in order.
- `AGNG app: post <memo#>` → that memo only after preflight; never reposts a platform that already has it; refuses held/posted.
- `AGNG app: post the 200 memos (complete posting progress) on all available platforms per sop` → 200 memos in catalog order from the next unposted, with per-memo rundowns (t3596u).
- Repo helper: `python3 scripts/vmb.py {status|next [N]|preflight <memo#> [platform…]|plan "<command>"|verify}`. `plan` only builds a checked plan; live posting only through the engine's own `state/control/LIVE` gate (Dispatch → "Enable LIVE posting…" and type LIVE). **The repo never posts by itself.**

### 4c. Content: video-only, voices, visuals
- **Videos only; no text-only posts** (Nov 11, 5:18 AM ET). AGNG/Spark posts = **Daniel voice** reading the post over **artwork** (public-domain museum art, e.g. Art Institute of Chicago); **every earlier text post is reposted as a video** (done as a "REPOST" series from Nov 11; 9 earlier text posts were the first reposts); new batch of 1,000 video posts; Spark capsule videos also Daniel voice at a paced rate (Nov 9). Edgar re-affirmed these on the Dec 3 call (positions 184263/184270/184272). **These Daniel-voice/artwork/repost rules govern AGNG and Spark lanes. Voice memos use Edgar's own memo voice, not Daniel.**
- Voice memos: caption = **word-for-word verbatim transcript** (never a summary), no hashtags; Spanish stays verbatim.
- **Only exception to video-only:** Threads — video longer than 5:00 → caption as a text-only thread (t3566u, Nov 26); Threads never skips.
- Video H.264/AAC, yuv420p, 1080p, sound checked; the same file goes to every platform for a memo.
- **Visual rule, memo 109 onward** (voice call Nov 25, 2:52 PM ET, final): each memo randomly gets a picture or a video (no preference). Picture used as-is. Video is muted (memo voice kept as audio), verbatim memo text overlaid on screen, looped to the full memo length. Pool includes people, places, things, videos, including anything tagged Happy or Gucci. Memos 108 and earlier keep original visuals.
- Edgar's taste (t3469u–t3470u): beautiful, artsy pictures chosen deliberately (his art, his son, nature); never random/ugly.
- **Exclusions**: no nipples, no buttocks, no artistic nudes (drawings/paintings, Picasso/Modigliani style), borderline excluded. NudeNet threshold 0.20; pool 2,805 of 2,882 (77 removed). **Never show** Lionel, Samantha, Christine Stevens, Judge Tricia Dare, **Joy Dominick**. Anonymize in captions only Lionel, Samantha, Christine Stevens, Judge Tricia Dare (never mention Samantha publicly).
- Photo pool + global no-reuse ledger: Studio `~/tmp/vm-posts/photo-pool/` (`photos_pool.txt`, `photos_used_ledger.tsv`, `manifest.tsv`, `jpeg/`); packer Studio `~/tmp/vm-posts/pack-more/pack_one.py` (~70% Edgar-only, else Memories/Favorites); box `pick_photo.py` refuses to run without the local pool; old `photos_peoplefree.txt` shuffle retired. 109–134 were reassigned with the global ledger and even year/month/category spread.
- Pre-post ID scan (`hooks/prepost_id_scan_fast.py`): SSN/ITIN/card patterns auto-hold the memo; number never logged; OCR (pytesseract) only on the box.
- Pack contract per memo: `x.txt`, `ig.txt`, `fb.txt`, `partNN.txt`, `vmNNN.mp4`.

### 4d. Platforms (order X → FB → IG pure → IG edgar → Threads → Bluesky → Truth → YouTube; host per `platforms.json`/SOP_CURRENT)
1. **X @pornotheologist** — Mini Chrome; ONE long post with video + full verbatim (X Premium); thread only above long-post limit; keep #1/#2 X threads as is; duplicate check on profile; verify playback; permalink.
2. **Facebook AntiGod NotGod page only** — Reel if it takes the full video, else regular page video; never truncate (host Mini via app; formerly Studio).
3. **Instagram @pure_atheologist** — Studio Chrome; Reel, `ig.txt`, cut at word boundary ending "… et cetera" over 2,200 chars; Original crop; Facebook cross-share OFF; "Unable to play media" preview is ignorable.
4. **Instagram @edgar.dela.cruz** — Mini Chrome, in parallel with IG pure (separate hosts; one Chrome posting session per profile). Air/box fallback.
5. **Threads @pure_atheologist** — Mini; video on first post + part01, further parts via "Add to thread"; ≤500 chars/part; >5:00 → text-only thread; never skip, never truncate.
6. **Bluesky edgarinthemoment.bsky.social** — Studio, API (stdlib port of `post_three.py` / `post_bsky_memo.py`); video <100 MB on first post; verbatim threaded ≤300 chars/part (numbered i/n per repo SOP; compiled says unnumbered — use numbered per SOP/HELP unless Edgar says otherwise); checks `canUpload`/`remainingDailyVideos` (0 → RATE_LIMITED, STOP); duplicate guard checks last 100 posts; app password only in Keychain `AGNG Posting/bluesky/edgarinthemoment.bsky.social`. Don't run box scripts and the app at once.
7. **Truth Social @daidalos** — **part 1 only, cut with "et cetera", no reply threads** (replies were being deleted after memo 44); STOP file `~/tmp/vm-posts/codex-truth/STOP` exists in the legacy lane; drivers untouched.
8. **YouTube @Daidalos_Zeus** (channel UCu8m4hZOpTtpmazTa3WffRg) — Studio Chrome, YouTube Studio upload; regular videos, never Shorts; title from catalog ≤100 chars; description verbatim ≤5,000 (repo SOP: "et cetera" cut; compiled: no cut — only cut if over 5,000); audience "not made for kids"; Public; **NEVER click Verify**; daily limit → RATE_LIMITED, STOP.

### 4e. Reporting
- **Rundown only** (t3563u): once a memo is live on all 8 (or all non-rate-limited) platforms, send ONE rundown with every platform + link or reason missing, in sequential memo order. No single-platform pings, no in-progress updates, no second rundown for an already-reported memo.

### 4f. Operating constraints
- One Chrome lane per browser profile (`studio_chrome.holder`, `mini_chrome.holder`); no double-driving a lane whose legacy driver runs without STOP.
- **Mini keeps ≥5 GB free** (app refuses packs within 1 GB of the floor; legacy `driver2.sh` only waited below 1.5 GB). Keep Mini mirrors <5 MB.
- Stop a platform on any warning/block/rate limit/verification prompt; resume only by a human/clear decision.
- All posting runs through the AGNG Posting Dispatcher (dry-run → dispatcher ON → LIVE), not ad-hoc scripts; no legacy launchers with approval/sandbox-bypass flags (Nov 28 rule).
- Psilocybin video: Edgar posted it himself — never repost.
- Write-forward: back up `*.bak-<reason>-<ts>` before every edit; iCloud sources are read-only for existing files (new create-once `.txt` allowed, t649u).

---

## 5. Source, download and send-log paths
**Box**: `/workspace/voice-memo-bot/` (repo mirror); `/workspace/voice-memo-bot-staging/` (CONTEXT-FORK-COMPILED.md, context-fork-summary.json, this file); `/workspace/GbotAR0/apps/`; `/workspace/voice-memo-posts/` (master ledger `posted.jsonl` 865 rows, 408,289 bytes, mtime Dec 1 12:08; 87 `.bak-*` snapshots; `ARCHIVE_CATALOG.csv` 223,424 bytes; `SOP.md`, `SCHEDULE.md`, `BACKLOG*.md`, `LANES.md`, `PARITY*`, `POSTING_AUDIT.csv/.md`, `CATCHUP_COUNTS.txt`, `VOICE_MEMO_POSTS.2026-11-24.txt` (29 lines, 6,021 bytes: early vm001/vm002 receipts), `backlog_bluesky_youtube.jsonl`, `frontier_live.txt`, `audio/`, `captions/`, `gate/`, `held/`, `ig_edgar/`, `mini_pos*.tar`); `/workspace/ig-edgar-catchup/posNNN/`; `/workspace/memo-report-state.{json,txt}`, `memo-progress-*.txt`; `/workspace/agng-posting-app/current`; `/workspace/vmx-ledger/ledger/`.
**Box transcripts (`/workspace/milestones/`)**: `ALL_VOICE_MEMOS.txt` and `ALL_VOICE_MEMOS.20261126T0427ET.txt` (byte-identical, 20,816,263 bytes, 473,390 lines, sha256 `83de1157e642273863bdfc7d0ce329033646c1e9376c9b5bda7b63abb4279e6d`, 2,312 memos, body 3,683,726 words); `VOICE_MEMO_TRANSCRIPTS.cumulative.{1118,1564,2006,2185,2273}.*.txt` (+ `VOICE_MEMO_TRANSCRIPTS.2273.zip` 6,636,552 bytes); `CANON_TXT.*`, `CANON_CONSOLIDATED.v4.parts/`, `VOICE_AGNG2_COMBINED.v1.parts/`, `INVENTORY.tsv`, `SENT.txt` (delivery log with sha256s). Do not dump; large.
**Studio** (`46e57831`): `~/Desktop/AGNG-Posting/state/{state.json,results.jsonl,claims.jsonl,jobs.jsonl,actions.jsonl,settings.json,dispatch_status.json,schedule_state.json,errors.jsonl,runs/<ts>-vmNNN-<platform>/}`; `~/tmp/vm-posts/{photo-pool,pack-more/{batch/posNNN,logs/pack.log,pack_one.py},agng-cache,codex-fb/{all_results.jsonl,batch,driver_fbfrontier.sh},codex-truth/{all_results.jsonl,STOP,batch,queue.txt},codex-ig-edgar,gate/{SOP.md,reconcile_gate.py,approved_through.txt},studio_chrome.holder}`; `~/vmx/` (transcription supervisor/ledger/milestones); `~/Desktop/VoiceMemosExport/`; Voice Memos library (2,244 local `.m4a`); `~/Desktop/voice-memo-bot`; `~/Desktop/GbotAR0/apps/`.
**Mini** (`ec55850d`): `~/Desktop/AGNG-Posting/state/` (results through Nov 26, 3:51 PM ET); `~/tmp/vm-posts/codex/{all_results.jsonl (374 rows through m133), driver.log, driver_done.txt (146 ids), STOP, queue2.txt, mNNN_results.jsonl, paused.txt, sync_mini_done.sh, mini_done.txt}`; `~/tmp/vm-posts/batch/posNNN/` (packs to pos158; hosted tars `https://sleek-serenity-ks7g.here.now/mini_posNNN.tar`); `~/Library/Group Containers/group.com.apple.VoiceMemos.shared/Recordings/CloudRecordings.db` (2,312 rows; 1,199 local `.m4a`); `~/Desktop/voice-memo-bot` (lean).
**Air** (`9a4a92f7`): `~/AGNG-Posting-App/current`, `~/Desktop/voice-memo-bot`; Google Drive lane sync `…/My Drive/vm-posts-lane-sync/mini_done.txt`.
**iCloud (Studio)** `~/Library/Mobile Documents/com~apple~CloudDocs/`: `ALL_VOICE_MEMOS.txt`; `REGEX SOURCE/VOICE_MEMO_TRANSCRIPTS/` (2,310 entries + `_INDEX*.tsv`); `VOICE MEMOS CANON SOURCE/` (9,693 files); cumulative transcript files; `VOICE_MEMO_TRANSCRIPTS_POSTED_1-107_2026-11-25.txt`; `VOICE_MEMO_POSTS.2026-11-24.txt`; handoff pack `AGNG Posting Continuations/VOICE_MEMOS_056-100_CONTINUATION_20261128T121213Z/` (0 new posts; for 56–100 X/FB/both IGs/Threads have receipts; Bluesky/YouTube/Truth deferred, 43 candidates each; project copy Studio `~/Desktop/AGNG-Posting/continuations/…`); earlier `AGNG-VoiceMemo-Handoff-026-085.zip` (523 MB, Nov 26, 12:14 PM ET call).
**Repo ledger sources** (declared in `data/POSTED-MEMOS.md`): Studio `state.json` (master merge Dec 1, 12:36 AM ET), Studio and Mini `results.jsonl`, box `posted.jsonl` (865 lines).
**Memo 158 links:** X https://x.com/pornotheologist/status/2126054343409598531 · IG pure https://www.instagram.com/p/DgN0vKIsXyD/ · Threads https://www.threads.com/@pure_atheologist/post/DgN_4D2llf3 · Truth https://truthsocial.com/@daidalos/posts/117684714060338536. (Not verified live by me; ledger-recorded.)

---

## 6. Open decisions and pre-flight checklist (no posting until Edgar says go)
**Decisions needed from Edgar**
1. Lift the Nov 26 pause? Is the Rhizome-first gate still in force (Rhizome ~25/100; voice memos wait on it)?
2. **Memo 119**: take down the SSN-exposing live posts (X, FB, IG pure, Bluesky, Truth)? Or rebuild/leave? (No action taken.)
3. Gaps **141 / 155**: need repack (repetition-loop failures) and an out-of-order call. **91** safe rebuild (son-safety, t3550u); **99** no video (1.15 s silence); **16** backfill (re-included, FB-only); **136** caption override "Tell me everything will be alright".
4. Post-batch break after 200: 8 hours or six days?
5. Bluesky memo 1 POSTED_BROKEN: delete (Edgar only) before a clean repost?
6. Bluesky caption numbering (i/n vs unnumbered) and YouTube "et cetera" cut — confirm; defaults here = repo SOP.
**Verification checklist before the first post**
- [ ] Mini free disk ≥5 GB (currently ~0.6–1.7 GiB reported); Mini↔Studio link restored.
- [ ] FB Advanced Protection finished (Edgar); IG edgar pack + sign-in; Truth sign-in verified on live profile; Bluesky `getUploadLimits` once; YouTube quota + exact-title duplicate check.
- [ ] Re-read `state.json`, `settings.json` (`vm_holds`, `vm_include`, `rhizome_first`), `dispatch_status.json` on Studio and Mini; confirm no posts after Nov 26, 3:51 PM ET.
- [ ] `python3 scripts/vmb.py verify` and `preflight 159` for every platform; no STOP files lifted without authorization.
- [ ] Catch-up first (reconcile): FB 20, IG edgar 29, Threads 4 (+ Bluesky 95, Truth 68, YouTube 153 at 10/day for 6 days after limits lift); then forward from **159**. Cap 200 reached after 44 more countable memos.
- [ ] Dry run (`/api/dryrun`, "Dry-run next 2") before any LIVE; one rundown per memo.
- [ ] Mirror plan after changes: Studio → GitHub (new commit, no force-push) → box/Air/lean-Mini with SHA-256 check.
Proposed repo write-forward step (not yet done): copy this file to `/workspace/voice-memo-bot/CONTEXT-FORK.md` plus `docs/context-fork/CONTEXT-FORK-COMPILED.md` and `context-fork-summary.json`, regenerate SHA256SUMS, commit, push, mirror.

---

## Appendix A — GbotAR0 Stream B `CONTEXT-FORK-COMPILED.md`, verbatim (unmodified copy; original file untouched)
# Voice Memo Bot — Operating Context Fork (GAR-73, Stream B)

Compiled: Thu Dec 3, 2026, ~8:15 AM ET (America/Detroit) by Grok Bot (read-only sweep: box `/workspace`, Mac Studio `46e57831`, Mac Mini `ec55850d` (read-only), bot memory).
Purpose: let the new **Voice Memo Bot** resume Edgar's voice-memo posting from the exact next memo with no duplicates.
Nothing was posted, changed, or cleared during this sweep. No STOP files touched. `AG_NG_GITHUB_TOKEN` not touched.

---

## 1. Executive state (verified)

| Item | Value | Evidence |
|---|---|---|
| Catalog total (Voice Memos app) | **2,312** recordings (2016-10-19 → 2026-11-24) | Mini `CloudRecordings.db` `ZCLOUDRECORDING` count = 2312 (read-only query); box `voice-memo-posts/ARCHIVE_CATALOG.csv` = 2312 rows; iCloud `ALL_VOICE_MEMOS.txt` header "ALL 2312" |
| Transcript status (all 2,312) | DONE 2,294 · DONE_TRANSCRIBED_FINAL_BUILD 1 · SKIPPED_NO_SPEECH 9 · UNRECOVERABLE 8 | iCloud `ALL_VOICE_MEMOS.txt` header (compiled 2026-11-26 4:27 AM ET) |
| **Memos posted (countable)** | **156** — live on X and/or IG @pure_atheologist (the batch-count rule) | Merge of box `posted.jsonl` + Mini app `state/results.jsonl` + Studio app `state/results.jsonl`; matches Studio app `state.json → batch1.count = 156` |
| Posted on any platform | 157 (156 + memo **16**, which is on Facebook only) | same merge |
| Posted set | Positions **1–158 except 16, 91, 99, 141, 155**, plus out-of-order **195, 252, 254** | same merge |
| Batch 1 progress | **156 / 200** (44 left to the batch-1 cap) | Studio + Mini app `state.json batch1 {cap 200, count 156, run_start 134, run_count 26}` |
| **Remaining (not countably posted)** | **2,156** = 2,312 − 156 | arithmetic on verified counts |
| Remaining breakdown | 2,151 forward positions (159–2312 minus 195/252/254) + 5 backfills (16, 91, 99, 141, 155) | |
| **Resume memo #** | **159** (strict sequential catalog order); skip 195/252/254 when reached | first catalog position after 158 with no X/IG-pure post |
| Last memo posted | **158** — Thu Nov 26, 2026, 3:44–3:51 PM ET (X, Threads, Truth via Mini app; IG pure via Studio app 2:08 PM ET) | Mini app results; Studio `state/runs/20261126T140812-vm158-instagram_pure_atheologist` |
| Posting since then | **None.** Studio dispatcher (Dec 1, 12:36 AM ET) and Mini dispatcher (Dec 2, 12:32 PM ET): "Nothing eligible right now" | `~/Desktop/AGNG-Posting/state/dispatch_status.json` on both |

Memo 158 links: X https://x.com/pornotheologist/status/2126054343409598531 · IG pure https://www.instagram.com/p/DgN0vKIsXyD/ · Threads https://www.threads.com/@pure_atheologist/post/DgN_4D2llf3 · Truth https://truthsocial.com/@daidalos/posts/117684714060338536

### 1a. Per-platform posted counts (voice memos)

| Platform / account | Posted | Owed in 1–158 (excluding 16, 91, 99, 141, 155) |
|---|---|---|
| X @pornotheologist | 156 | 0 |
| Facebook — AntiGod NotGod page | 137 (includes 16) | 20: 137–140, 142–154, 156–158 |
| Instagram @pure_atheologist | 156 | 0 |
| Instagram @edgar.dela.cruz | 127 | 29: 114, 115, 119, 131–140, 142–154, 156–158 |
| Threads @pure_atheologist | 151 | 4: 109, 119 (SSN skip), 130, 131 |
| Bluesky edgarinthemoment.bsky.social | 58 (through 122) | 95: 46, 54–90, 92–98, 100–115, 123–140, 142–154, 156–158 |
| Truth Social @daidalos | 85 (through 158) | 68: 45–90, 92–98, 100–106, 108–115 |
| YouTube @Daidalos_Zeus | 0 | all 153 |

Studio app `state.json` platform `posted_vm`: X 145, FB 137, IG pure 156, IG edgar 127, Threads 141, Bluesky 57, Truth 75, YouTube 0. That snapshot was generated Nov 26 at 2:18 PM ET, so it is missing the Mini app's 149–158 X/Threads/Truth posts. The merged numbers above are authoritative.
Six platforms complete (X, FB, both IGs, Threads, Truth): 57 memos. X + FB + both IGs: 127 memos.

### 1b. Backfills and holds
- **16** — `vm_include` (was SKIPPED_BY_OWNER as nearly silent and later re-included). Only on Facebook (https://www.facebook.com/reel/1685225313270906). Still owed on the other platforms.
- **91** — held (`vm_holds`). Needs an authorized safe rebuild (son-safety, t3550u).
- **99** — held (`vm_holds`). No prepared video.
- **119** — held (`vm_holds`). The video visibly exposed a full SSN. It is already on X/FB/IG pure/Bluesky/Truth; Threads and IG edgar skipped it. Don't post it anywhere else unless it is rebuilt.
- **141, 155** — never packed: Studio `pack-more/logs/pack.log` shows "FAIL 141 QFAIL repetition loop" (Nov 25, 11:02 AM) and "FAIL 155 … repetition loop" (11:38 AM). They need a repack before posting.
- **136** — `caption_overrides`: "Tell me everything will be alright"; `queue_add [136]`.
- Psilocybin video: Edgar posted it himself. Never repost it.
- vm001 (I-75) was posted out of order on X and Bluesky. It isn't a canon memo, so don't repost it. #1 Brené Brown has the X post from vm002-verbatim. Bluesky #1 is POSTED_BROKEN; don't duplicate it until Edgar deletes it.

### 1c. Discrepancies vs. brief (flagged; numbers were not invented)
- Brief said "GAR-21: batch 1 at 115/200". **No file on the box, Studio, or Mini shows 115/200.** Both apps show 156/200. The closest figure is the box `memo-report-state.txt`, which showed 144/200 at 11:54 AM ET on Nov 26, and that later rose to 156.
- Brief said "vm_include 16/91/136". **Studio and Mini `state/settings.json` both say `vm_include: [16, 136]`, and `vm_holds: [91, 99, 119]`.**
- "Mini driver stopped after memo 133" is **confirmed**, but only for the legacy `driver2` (Mini `codex/driver.log`: "2026-11-26 08:28:10 m133 done / STOP (driver2)"). Posting of 134–158 then moved to the AGNG Posting app (Mini + Studio).

---

## 2. Why posting is stopped now (blockers, verified)

1. **Owner pause.** Thu Nov 26 ~2:41 PM ET: Edgar paused voice-memo posting until he has more tokens and asked for the remaining work to be offloaded into handoff packs. (Bot memory. The Mini app finished its in-flight queue through 158 at 3:51 PM ET.)
2. **Rhizome-first gate.** Both apps run `rhizome_first: true`, `memos_after_rhizome: true`. Voice memos wait until all 100 Rhizome videos are done on every platform. Current Rhizome counts: X 25, FB 25, IG pure 25, IG edgar 12, Threads 25, Bluesky 25, YouTube 1, Truth 0 (out of 100).
3. **Facebook STOP.** Since Nov 26, 10:28 AM ET, vm137 has shown "Your account requires stronger security" (Advanced Protection). Edgar has to finish that setup.
4. **IG @edgar.dela.cruz STOP or disabled.** The Mini app auto-stopped at 2:16 PM ET on Nov 26 ("video file missing", vm131 BLOCKED_PREP). Studio state shows it disabled.
5. **Bluesky.** STOP plus `daily_vid_limit_exceeded`. The Nov 27 continuation check got HTTP 401 `canUpload=false`. No reset time was returned, so recheck the real quota once and don't assume midnight.
6. **YouTube.** STOP. The daily upload limit hit on Nov 25. On Nov 27 browser-control contention meant no upload was attempted. Check quota and exact-title duplicates first.
7. **Truth Social.** The Studio app route is disabled. On Nov 27 the in-app browser showed Sign In, not the composer. Verify the live profile and receipts before posting.
8. **Mini disk below the 5 GB floor.** The Mini app collector logged `ENOSPC` (No space left on device) on Dec 2 at 12:32–12:46 PM ET. Today's `df` shows 1.7 GiB free (the parent reported 860 MiB). **The Mini lanes must not post until there is ≥5 GB free.**

---

## 3. Standing rules (all, to date)

### 3a. Source, order, batches, cadence
- Canon source for order and audio is the **Voice Memos app library: 2,312 recordings (~662 h), oldest first**, starting 2016-10-19 with "The Metrics of Brené Brown", then "The Paradox of Number". The second source is the iCloud REGEX VOICE MEMOS CANON SOURCE (usable=true and verbatim=true only).
- **Strict sequential catalog order** (Nov 25, ~7:08 PM ET, t3482u) replaced the random order. 195, 254 and 252 had already gone out of order. Skipped or held numbers don't count.
- **A batch is 100 actually posted memos** (t3139u). Skipped, blocked or held positions don't count. The queue keeps extending until 100 are live. No clock cutoff (t3116u).
- **Batch 1 = 200 actually posted** (voice call, Nov 25, 10:55 AM ET). After batch 1, take an **8-hour break**. The app also encodes `batch1_done_break_days: 6` (six-day break after batch 1). As of Nov 26 ~11:46 PM ET, Edgar restored the post-batch pause to 8 hours after the active Rhizome posts and the 200-memo batch are finished. App settings: `batch_break_after_posts 100`, `batch_break_hours 8`, `vm_batch_cap 200`, `batch_start_memo 134`, `batch_run_size 200`.
- During each 8-hour pause, Threads crossposting of old X posts (100/day) and other backlog posting resume on Mini Chrome. Stop them and free Chrome before the next memo batch.
- **Every 10 memos, reconcile** (`reconcile_gate.py`). Bring every platform up to the current memo number. Gating set: X, FB, IG pure, IG edgar. Threads, Bluesky, Truth and YouTube are reported but don't gate. No platform should drift more than 10 memos behind the leader unless it is STOPped.
- **Rate limit or block** (voice call, Nov 25, 10:56 AM ET): stop that platform, break its run, and archive its queue. Never retry into a block. **Once the limit lifts, post 10 videos per day for 6 days, then return to full speed.**
- The 100-posts-then-8-hour-break cadence applies to all scheduled posting, including Bluesky (voice call, Nov 25, 9:44 AM ET).
- Per-platform minimum intervals in the app: X 8 min, FB 8, Threads 8, IG pure 10, IG edgar 10, YouTube 10, Bluesky 2. Dispatch tick: 20 s.
- AGNG collage batch (context, Nov 11, 6:10 AM ET): 1,001 collage videos with **no daily caps**, one every **10 minutes** until midnight ET. Speed up if behind. Pause only a platform that warns or blocks.
- The Truth Social 5,000-post backlog starts with the voice-memo posts (Nov 25, ~2:06 PM ET).

### 3b. Content: videos only
- **Videos only, no text-only posts** (Nov 11, voice t2776ua1). AGNG and Spark posts use the **Daniel voice** speaking the post over **artwork from the internet**. **Every earlier text post is reposted as a video.** A new batch of 1,000 video posts. Spark capsule videos also use the Daniel voice at a paced rate (Nov 9).
- **Voice memos** use Edgar's own memo voice (not Daniel) over a visual. The caption is the **word-for-word verbatim transcript**, never a summary. No hashtags. Spanish stays verbatim.
- **Only exception to video-only:** Threads. If the video is longer than 5:00, post the caption as a **text-only thread**. Threads never skips a memo (t3566u, Nov 26).
- Video: H.264/AAC, yuv420p, **1080p**, sound checked. The same video file goes to every platform for a memo.
- **Visual rule from memo 109 on** (voice call, Nov 25, 2:52 PM ET, final): each memo randomly gets **a picture or a video**, with no preference. A picture is used as-is. A video is **muted with the memo voice kept**, the **verbatim memo text overlaid**, and **looped to the full memo length**. The pool covers people, places, things and videos, including anything tagged Happy or Gucci (2:51 PM). Memos 108 and earlier keep their original visuals.
- Edgar's standard (t3469u–t3470u): choose **beautiful, artsy pictures deliberately** (his art, beautiful photos of his son, nature), not random or ugly ones.
- **Exclusions** (2:50 PM ET): **no nipples, no buttocks, no artistic nudes** (drawings or paintings, Picasso/Modigliani style). NudeNet pool: 2,805 of 2,882, threshold 0.20. **Never show** Lionel, Samantha, Christine Stevens, Judge Tricia Dare, or **Joy Dominick** (Edgar's BFF).
- **Anonymize in captions only:** Lionel, Samantha, Christine Stevens, Judge Tricia Dare.
- Photo pool and global no-reuse ledger: Studio `~/tmp/vm-posts/photo-pool/` (`photos_pool.txt`, `photos_used_ledger.tsv`, `manifest.tsv`, `jpeg/`). Packer: Studio `~/tmp/vm-posts/pack-more/pack_one.py`. The old 18-photo `photos_peoplefree.txt` shuffle is retired.
- **Pre-post ID scan** (`hooks/prepost_id_scan_fast.py`): SSN, ITIN or card patterns put the memo on hold, and the number is never logged. The OCR module (pytesseract) exists only on the box.
- Pack contract for each memo: `x.txt` (full verbatim), `ig.txt` (cut with "et cetera" at 2,200 chars), `fb.txt` (full verbatim), `partNN.txt` (thread parts), `vmNNN.mp4`.

### 3c. Platforms (all 8, in posting order, t3562u / t3487u–t3489u)
1. **X @pornotheologist.** Chrome desktop, ONE long post with the video and full verbatim text. Thread only if it's over the long-post limit (t3104u). Keep the existing #1/#2 X threads as they are. Host: Mini Chrome.
2. **Facebook: AntiGod NotGod page only.** Use a Reel if it takes the full video, otherwise a regular page video. Never truncate. Host: Mini Chrome via the app (formerly Studio).
3. **Instagram @pure_atheologist.** Studio Chrome (moved Nov 26, 9:05 AM ET, t3602u). Caption cut with "et cetera" at 2,200 chars. Original crop, Facebook sharing off.
4. **Instagram @edgar.dela.cruz.** Mini Chrome. These run in parallel with IG pure on separate hosts. Sign-in is Edgar's own, via "Continue with Facebook". Never type an IG password.
5. **Threads @pure_atheologist.** Long captions threaded (≤500-char parts), full verbatim. Over 5:00 means a text-only thread, never a skip.
6. **Bluesky edgarinthemoment.bsky.social.** API (`post_bsky_memo.py`): video on the first post, verbatim threaded in unnumbered ≤300-char parts. Watch the daily video limit. Stop on any warning. Uses the 100-posts / 8-hour cadence.
7. **Truth Social @daidalos.** **Part 1 only, cut with "et cetera", no reply threads** (reply parts were being deleted after memo 44). Credentials only via secure fill (`vault_6194011`) if a session drops.
8. **YouTube @Daidalos_Zeus** (channel UCu8m4hZOpTtpmazTa3WffRg). **Regular videos, never Shorts.** Description verbatim with no "et cetera" cut. **Never click Verify.** Host: Studio Chrome.

### 3d. Reporting
- **Rundown only** (t3563u, Nov 26): once a memo is live on all eight platforms, or on all that aren't rate-limited, send **one** rundown listing every platform with its link or the reason it's missing, in sequential memo order. **No single-platform pings and no in-progress updates.**
- Every 10-memo reconcile writes `CATCHUP_CHECK.md` (or a jsonl line): the 10 numbers, a per-platform missing list, and whether posting may continue.

### 3e. Playable commands (AGNG Posting app)
- `AGNG app: post next` posts the next memo in send-log order to all active platforms, then sends a per-platform rundown with links (t3593u).
- `AGNG app: post next N` posts the next N in order.
- `AGNG app: post <memo#>` posts a specific memo and never reposts to a platform that already has it.
- `AGNG app: post the 200 memos (complete posting progress) on all available platforms per sop` posts 200 memos in catalog order from the next unposted one, with per-memo rundowns (t3596u).

### 3f. Operating constraints
- **Write-forward-only mode.** Never delete or overwrite existing posts or ledgers. Add new receipts only. Back up before every edit (`*.bak-<reason>-<ts>`). iCloud SOURCE is read-only for existing files. New create-once `.txt` files are allowed (t649u).
- **Maximum rigor:** a post counts only with a permalink and verified playback (`video_plays`, `verified_live`). Dedupe against `posted.jsonl`, the lane `driver_done.txt` files and the app `claims.jsonl` before every post. Check any uncertain upload before retrying.
- **Mini keeps ≥5 GB free.** The app enforces this. Legacy `driver2.sh` only waited below 1.5 GB.
- **One Chrome lane per browser profile** (`studio_chrome.holder`, `mini_chrome.holder`).
- **Stop a platform on any warning, block, rate limit or verification prompt.**
- **No passwords or tokens** are typed or stored. The app keeps Keychain flags only.
- As of Dec 2, the bot does platform sign-in itself using existing Chrome/Safari sessions on the Studio, Mini, Air or box (and Keychain when needed). Ping Edgar only for 2FA or a sign-in the bot can't complete.
- No legacy launchers with approval or sandbox-bypass flags (Nov 28 continuation rule).
- **All posting runs from the AGNG Posting app** (operational since Nov 26), not from per-platform scripts.

---

## 4. Source and download references

**Catalog and audio**
- Mini Voice Memos DB (canon order): `~/Library/Group Containers/group.com.apple.VoiceMemos.shared/Recordings/CloudRecordings.db` (2,312 rows). Local `.m4a` on the Mini: 1,199.
- Studio Voice Memos Recordings: same path on the Studio. Local `.m4a`: 2,244.
- Studio `~/Desktop/VoiceMemosExport/`. Box `/workspace/voice-memo-posts/ARCHIVE_CATALOG.csv` (position, date_et, title, duration_s, uuid, folder, flags).
- Transcription pipeline (Nov 24): Studio `~/vmx/` (supervisor, workers, ledger). Box mirror `/workspace/vmx-ledger/ledger/` (RESUME.md, EFFECTS.jsonl, RECONCILE.*.json). The Mini read-only bridge key comment is `vm-transcribe-bridge-20261124` (undo steps are in RESUME.md).

**iCloud** (`~/Library/Mobile Documents/com~apple~CloudDocs/` on the Studio)
- `ALL_VOICE_MEMOS.txt`: all 2,312 transcripts, numbered 0001–2312.
- `REGEX SOURCE/VOICE_MEMO_TRANSCRIPTS/`: 2,310 entries, with `_INDEX.tsv`, `_INDEX.v2.20261126T0427ET.tsv`, `_INDEX.v3.20261126T0535ET.tsv`.
- `VOICE MEMOS CANON SOURCE/`: 9,693 files (per-memo `.txt`, `.timestamps.txt`, `.sha256`).
- `VOICE_MEMO_TRANSCRIPTS.cumulative.{1118,2006,2273}.*.txt`, `VOICE_MEMO_TRANSCRIPTS_POSTED_1-107_2026-11-25.txt`, `VOICE_MEMO_POSTS.2026-11-24.txt`, `CANON_CONSOLIDATED.20261125T0615ET.v4.txt.xz`, `VOICE_AGNG2_COMBINED.20261125T0943ET.v1.txt.xz`.
- **Handoff pack:** `AGNG Posting Continuations/VOICE_MEMOS_056-100_CONTINUATION_20261128T121213Z/`. It contains START_HERE, MANIFEST, MEDIA_INDEX, RECEIPTS_056-100 and per-platform caption files. 0 new posts. For 56–100, X/FB/both IGs/Threads all have receipts. Bluesky, YouTube and Truth are deferred, with 43 candidates each. Project copy: Studio `~/Desktop/AGNG-Posting/continuations/…`
- AGNG and Rhizome zips (related lanes, not voice memos): `AGNG Rhizome - Nine-Minute Grok Context.zip` (and ` 2.zip`), `AGNG Rhizome — Human Narrator Pack — Episodes 100–026.zip`, `Rhizome 26 through 100/`, `AGNG-Handoff-026-034.zip` … `AGNG-Handoff-080-085.zip` (7 zips), `AGNG2/`.

**Packs and media**
- Studio `~/tmp/vm-posts/pack-more/batch/posNNN/` (rebuilt 109+ packs) and `pack-more/logs/pack.log`. Studio `~/tmp/vm-posts/agng-cache/`.
- Mini `~/tmp/vm-posts/batch/posNNN/` (packs up to pos158). Mini `codex/queue2.txt`, whose packs are hosted at `https://sleek-serenity-ks7g.here.now/mini_posNNN.tar`.
- Studio lane batches: `codex-fb/batch/`, `codex-truth/batch/`, `codex-ig-edgar/batch/`. Box `/workspace/ig-edgar-catchup/posNNN/`.
- Google Drive lane sync (for the Air): `GoogleDrive-de0la0cruz@gmail.com/My Drive/vm-posts-lane-sync/mini_done.txt`.

## 5. Activity logs and send-logs
- **Master ledger (box):** `/workspace/voice-memo-posts/posted.jsonl` (865 rows, last ingest Nov 26 ~2:33 PM ET), plus about 40 `.bak-*` snapshots.
- **AGNG Posting app (live):** `~/Desktop/AGNG-Posting/state/` on the Studio and the Mini: `results.jsonl`, `claims.jsonl`, `jobs.jsonl`, `actions.jsonl`, `state.json`, `settings.json`, `dispatch_status.json`, `schedule_state.json`, `errors.jsonl`, `runs/<ts>-vmNNN-<platform>/`. The Mini app has the 134–158 X/Threads/Truth receipts (through Nov 26, 3:51 PM ET). The Studio app has the IG-pure 134–158 runs.
- App saved copies: box `/workspace/agng-posting-app/current` (+ `snapshots/`, `PROGRESS.md`, `sop/SOP_CURRENT.md`, `sop/sop_current.json`), Studio `~/AGNG-Posting-App/current`, Mini `~/AGNG-Posting-App/current`, Air `~/AGNG-Posting-App/current`.
- Legacy lanes: Mini `~/tmp/vm-posts/codex/` (`all_results.jsonl` 374 rows through m133, `driver.log`, `driver_done.txt` with 146 ids, `STOP`, `queue2.txt`, `mNNN_results.jsonl`). Studio `~/tmp/vm-posts/codex-fb/all_results.jsonl` (137 rows, through 131), `codex-truth/all_results.jsonl` (52 rows, through 131), `codex-ig-edgar/`, `gate/` (`SOP.md`, `reconcile_gate.py`, `approved_through.txt`).
- Box reporting state: `/workspace/memo-report-state.json`, `memo-report-state.txt`, `memo-progress-*.txt`. Box SOP docs: `voice-memo-posts/{SOP.md,SCHEDULE.md,BACKLOG.md,BACKLOG_2026-11-25.md,LANES.md,PARALLEL_FEED_FROM_109.md,PHOTO_POOL.md,CATCHUP_COUNTS.txt,POSTING_AUDIT.csv,PARITY.csv,backlog_bluesky_youtube.jsonl}`.
- Mini → Studio sync loop: Mini `codex/sync_mini_done.sh`. It is still running, and it **fails to reach the Studio** at `192.168.1.21:18765` (LAN down, as of 8:03 AM ET today). It copies `mini_done.txt` locally and to Drive.

## 6. Resume checklist for Voice Memo Bot
1. Confirm Edgar has lifted the Nov 26 pause and decided whether the Rhizome-first gate still applies. Rhizome is 25/100 on most platforms.
2. Free the Mini to ≥5 GB before any Mini lane runs.
3. Clear blockers one at a time: FB Advanced Protection (Edgar), IG edgar pack/sign-in, Truth sign-in, then recheck Bluesky and YouTube quotas.
4. Run catch-up first with the reconcile rule: FB 20, IG edgar 29, Threads 4. Bluesky, Truth and YouTube backlogs go at 10/day for 6 days once their limits lift.
5. Then go forward from **memo 159** in strict catalog order. The batch-1 cap is reached at 44 more countable memos (156 → 200). Then take the break.
6. Backfill 16, 141 and 155 when their packs are ready. Keep 91, 99 and 119 held unless Edgar releases them.
7. Send rundown-only reports. Write-forward only.


## Appendix B — context-fork-summary.json, verbatim

```json
{
 "compiled_et": "2026-12-03 ~08:15 America/Detroit",
 "stream": "GAR-73 Stream B",
 "mode": "read-only sweep",
 "catalog_total": 2312,
 "catalog_evidence": [
  "Mini CloudRecordings.db ZCLOUDRECORDING=2312",
  "box ARCHIVE_CATALOG.csv=2312 rows",
  "iCloud ALL_VOICE_MEMOS.txt header ALL 2312"
 ],
 "transcript_status": {
  "DONE": 2294,
  "DONE_TRANSCRIBED_FINAL_BUILD": 1,
  "SKIPPED_NO_SPEECH": 9,
  "UNRECOVERABLE": 8
 },
 "posted_countable_x_or_igpure": 156,
 "posted_any_platform": 157,
 "posted_set": "1-158 except 16,91,99,141,155; plus 195,252,254",
 "fb_only": [
  16
 ],
 "batch1": {
  "count": 156,
  "cap": 200,
  "left_to_cap": 44
 },
 "remaining_not_countably_posted": 2156,
 "remaining_forward": 2151,
 "backfills": [
  16,
  91,
  99,
  141,
  155
 ],
 "resume_memo": 159,
 "skip_when_reached": [
  195,
  252,
  254
 ],
 "last_posted": {
  "memo": 158,
  "et": "2026-11-26 15:44-15:51"
 },
 "per_platform_posted": {
  "x": 156,
  "facebook": 137,
  "instagram_pure_atheologist": 156,
  "instagram_edgar.dela.cruz": 127,
  "threads": 151,
  "bluesky": 58,
  "truthsocial": 85,
  "youtube": 0
 },
 "owed_1_158": {
  "facebook": 20,
  "instagram_edgar.dela.cruz": 29,
  "threads": 4,
  "bluesky": 95,
  "truthsocial": 68,
  "youtube": 153,
  "x": 0,
  "instagram_pure_atheologist": 0
 },
 "holds": {
  "vm_holds": [
   91,
   99,
   119
  ],
  "vm_include": [
   16,
   136
  ],
  "pack_failed": [
   141,
   155
  ]
 },
 "blockers": [
  "owner pause 2026-11-26 ~14:41 ET",
  "rhizome_first gate (rh 25/100 most platforms)",
  "facebook STOP advanced protection",
  "ig_edgar STOP/disabled",
  "bluesky daily_vid_limit",
  "youtube STOP",
  "truth sign-in/disabled",
  "mini disk < 5GB floor (ENOSPC 2026-12-02)"
 ],
 "discrepancies": [
  "GAR-21 115/200 not found on any host; apps show 156/200",
  "vm_include is [16,136] not 16/91/136"
 ],
 "files": {
  "context_fork": "/workspace/voice-memo-bot-staging/CONTEXT-FORK-COMPILED.md",
  "summary": "/workspace/voice-memo-bot-staging/context-fork-summary.json"
 }
}
```
