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

---

## Verified Cross-Audit Addendum (2026-12-03)
Full verified edition: `docs/CONTEXT-FORK-VERIFIED.md` (cross-audited against the repo ledger, box `posted.jsonl`, and engine SOPs; the text above is preserved unchanged). Key verified deltas:
- **X 155 vs 156 and Bluesky 57 vs 58**: both differ by exactly memo 1 ("The Metrics Of Brené Brown"). An X post (vm002-verbatim) and a POSTED_BROKEN Bluesky post exist from the early Nov 24 hand-posts; the repo ledger lists memo 1 as X skipped / Bluesky queued. Do not repost either; append a corrected ledger row rather than editing. Countable batch-1 = 156/200; the "115/200" GAR-21 figure was a Nov 25 ~9 PM ET snapshot.
- **Memo 119 SAFETY FLAG**: its video visibly exposed a full SSN and is live on X, Facebook, IG @pure_atheologist, Bluesky and Truth Social. Whether to take those posts down is Edgar's decision; no action taken. Keep 119 held.
- **Break after batch 1**: Edgar restored the post-batch pause to **8 hours** on Nov 26 (~11:46 PM ET); engine settings still carry `batch1_done_break_days 6` and `SOP.md`/`README.md` still say six days. Pending Edgar's confirmation.
- **Gaps 141 and 155** never packed (repetition-loop QFAIL, Nov 25); `scripts/preflight.py` now refuses them ("unposted gap pending Edgar decision"). 16 was re-included (`vm_include [16, 136]`, Facebook only); 91/99/119 stay held.
- **Current routing is `docs/engine-sop/platforms.json`**: IG @pure_atheologist on Studio, IG @edgar.dela.cruz on Mini, Facebook listed on Mini, X/Threads on Mini, Bluesky on Studio via API. Older HELP/SCHEDULE_RULES text differs.
- **8 active blockers**: Edgar's Nov 26 pause; Rhizome-first gate (~25/100); Facebook Advanced Protection STOP; IG edgar STOP/disabled; Bluesky daily video limit; YouTube STOP; Truth Social sign-in; Mini disk below the 5 GB floor. No post has been made since Nov 26, 3:51 PM ET and none is authorized until Edgar says go.

---

## ElevenLabs AI Creator Voice SOP Addendum (2026-12-03)
Edgar's new standing rule (group chat, 2026-12-03). The earlier line in §3 ("AGNG and Spark posts use the **Daniel voice**…", and the Nov 9 Spark capsule Daniel pacing) is preserved unchanged above and is **superseded going forward** for generated audio:
- **Generated video/podcast voiceovers** (AGNG/Spark text-to-video, narrated posts, podcast intros/outros, narrated/generated episodes) → **ElevenLabs AI**, Edgar's **Creator** subscription via **Chrome**, **female or male voice, French or English, as specified** per job.
- **Voice memos** (every memo, incl. the Poetic Voice Memos from `109+`) → **Edgar's own original recording**; re-voice only if Edgar explicitly says so for that memo.
- Full SOP: `docs/SOP-ELEVENLABS-VOICE.md`; config: `data/voice-config.json`. No login to Chrome/ElevenLabs was performed by this addendum.


## Cloudflare rhizome control-room MO Addendum (2026-12-03)

Edgar directed the room to take the best parts of the Cloudflare rhizome control-room schematic into the master task list, modus operandi, and standing SOP (group chat, 2026-12-03). Lane-scoped record for Voice Memo Bot (this addendum does not change any posting ledger, hold, or pause above):

- Full MO: `docs/MODUS-OPERANDI.md`. SOP §9. Tasks: `MASTER-TASK-LIST.md` (VMB-CF-01…04). Public-safe registry record: `registry-entry.json` (group `group/02-independent-bot-apps`).
- Hub/deploy (Workers, domain, Cloudflare secrets, four-host heartbeat install) is owned by GbotAR0. This lane does not deploy, buy a domain, or set secrets, and does not claim GREEN or LIVE.
- Registry remains the single source of truth; public metadata only (name/slug/pointer) — never paths, content, or secrets. AGNG2 stays pointer-only.
- Heartbeat resume stamp schema: `state/LAST_EDGE.json.example`. Box systemd unit is documentation only (`docs/vmb-heartbeat.service.example`); not installed by this addendum.
- Edgar's "100 agents / 1000 sub-agents" ask is honored as SOP-Parallelism across disjoint repos/hosts within the 4–6 concurrent cap, not literal fan-out on this repo.


## Edgar's decisions addendum (2026-12-03 ~9:50 PM ET, America/Detroit)

Recorded write-forward from Edgar in Master Team 2. This addendum does not authorize any post, and it does not change `data/posted-memos.json`.

- **Priority order:** copy files into Edgar's AI Applications across hosts first, then the website, then posting catch-up. Posting is the lesser priority and waits until the website is done.
- **Bluesky:** resume from the last memo already on Bluesky. Do not restart at memo 1. Do not start a 10-a-day ramp as if the account were empty.
- **Chrome routing:** voice-memo posting uses the Mac Studio Chrome; Aphorisms reels use the box.
- **Mini video packs 159+:** copy (rsync without `--delete`) to the Studio and post from the Studio so the Mini stays above the 5 GB floor. Do not remove anything from the Mini. (Check on 2026-12-03 ~9:52 PM ET, America/Detroit: the documented Mini path `~/tmp/vm-posts/batch/` is no longer present, and no `pos159+` / `vm159.mp4` was found on the Mini, in Drive `vm-posts-lane-sync`, or by Spotlight. Studio already has 96 packs at `~/tmp/vm-posts/pack-more/batch/` for pos159–260, missing 197, 203, 207, 208, 210 and 246. Nothing was copied or deleted.)
- **Holds 141 and 155:** stay on hold until the website is finished and the file copies into Edgar's AI Applications / iCloud are done. They may be prepared in parallel, but they must not be prioritized or posted yet.
- **Edgar's Life podcast:** mark the feed explicit (`<itunes:explicit>true</itunes:explicit>` in `feed.xml` and `feed-video.xml`). YouTube keeps pulling the RSS feed unless and until the manual video-upload process in this repo is used (`docs/SOP-YOUTUBE-MANUAL-UPLOAD.md`, `scripts/yt_upload_plan.py`, play command `vmb.yt.upload-plan` via `./run.exe` / Ollama at `127.0.0.1:11434`). No YouTube or social posts are authorized by this addendum.

## 2026-12-04 5:33 PM ET addendum: video podcasts + Apple direct upload
Per Edgar: Apple is direct upload only (paid Podcasters Program, no RSS for Apple); every show keeps the same name and episodes on YouTube, Spotify and Apple; episodes are video (mp4) wherever allowed. Edgar's Life stays a separate show from AntiGod NotGod Rhizombics (6842717667). See `docs/SOP-PODCAST-VIDEO-DIRECT-UPLOAD.md`, `data/podcast-episodes.v2-video.json`, `data/podcast-upload-status.json`. HOLD until Edgar's explicit go per platform.

## 2026-12-04 8:25 PM ET addendum (America/Detroit): Edgar's GO to resume voice-memo posting
Recorded write-forward from Edgar in Master Team 2 (GO at 7:59 PM ET). Text above is preserved unchanged; where it conflicts, this note supersedes it going forward.
- **Resume now, from memo 109 onward, on all platforms**, starting each platform from its own last posted memo; never re-post a memo a platform already has. Per-platform queue: `data/vm-resume-queue-20261204.json`.
- **Memo 119 released after rebuild.** The video's still is a photo of a Social Security card that shows the number *and the name of an excluded person*, so the whole frame was blurred (not just the number). Proof: ID scan CLEAN, 0 frames with any 2+-digit token, 0 frames with the name. Rebuild: Studio `~/tmp/vm-posts/vm119-blur-rebuild-20261204/pos119-rebuild/` (original pack untouched). Already-live 119 posts that show the card (X, Facebook, IG @pure_atheologist, Bluesky, Truth) are listed in `docs/VM-POSTING-AUDIT.md`; removal is for Edgar/GbotAR0 to decide, nothing was deleted.
- **Memos 203 and 208 released.** The legal-word holds were false positives ("royal court" in a Stendhal reading; "actions are judged" in a Dostoevsky reflection). Packed 2026-12-04 with hand-picked visuals: 203 = Collage-album art (Picasso still life), 208 = Edgar-only clothed portrait. Exclusions respected (no Lionel, Samantha, Christine Stevens, Judge Tricia Dare, Joy Dominick; no nipples, buttocks, artistic nudes).
- **Silence rule:** skip only memos that are pure silence (no actual words), logged with the reason. Anything with Edgar's voice, poetry or context posts. Check of 109–215 transcripts: no pure-silence memos (197 "La tierna. larmes froides." and 207/210/246 are poetry and post; they still need packs).
- **Aesthetics vary** memo to memo (pornotheologic, Edgar's style): alternate art / portraits / scenes / clips so packs don't look repetitive.
- **Audit:** every memo/platform/live link/time is appended to `data/vm-posting-audit.jsonl` with a readable `docs/VM-POSTING-AUDIT.md`, and a copy is filed forward-only into Studio `~/Desktop/Chaucer/voice-memo-audit/` so Chaucer knows exactly what has been posted.
- **Mini below its 5 GB floor:** no media staged on the Mini; IG @edgar.dela.cruz is PENDING and catches up once the Mini is back above 5 GB. All other platforms run from the Studio.
- **New iCloud rule (GbotAR0):** never run find, stat, du, rsync or grep over `~/Library/Mobile Documents` / iCloud Drive on any Mac; use ls or brctl only. Photos are exported item-by-item, never by scanning iCloud Drive.
- A post counts only with a verified live URL. Stop a platform on any rate limit/block and archive its queue.

## 2026-12-04 8:08 PM ET podcast rule (Edgar), supersedes earlier audio-only-Spotify wording
Apple Podcasts = **audio by direct upload**. YouTube **and Spotify** both get the **same animated, captioned video**. Still HOLD per platform until Edgar's go after review.

## 2026-12-04 9:15 PM ET addendum (Edgar t3945u, relayed by GbotAR0 8:30 PM ET)
- **Driver:** Codex CLI is out of credits until Dec 10, 7:07 AM. The AGNG Posting app's Chrome adapter now runs **Grok headless** (`grok -p`, permission-mode dontAsk + narrow allow rules; never always-approve) through `~/Desktop/AGNG-Posting/hooks/grok_exec_shim.py`, which drives Edgar's default-profile Chrome only through Apple Events JS (`hooks/chrome_ae.py`, own tabs only). Config change: `config/hosts.json` studio `codex` → shim (original kept as `codex_original`; backup `config/hosts.json.bak-pre-grok-driver-20261204T2045ET`). Claude is the fallback only if Grok can't. No Grok TUI window was opened for this lane.
- **Stops cleared (Edgar approved):** `STOP_x` and `STOP_bluesky` moved (not deleted) into `state/control/_cleared-20261204/`. Bluesky's quota is checked by the adapter before every upload.
- **Memo 119:** released only as the fully blurred rebuild (`~/tmp/vm-posts/agng-cache/pos119`, found first by the app). Held list forward-only: `hosts.json` studio `held_files` → `~/tmp/vm-posts/codex/held_ids.20261204-119-released.txt` (originals untouched, kept as `held_files_original`); `CLEAN memo=119` appended to the scan result. The five old live 119 posts stay up (Edgar).
- **YouTube (supersedes "YouTube only via the Edgar's Life feed, no standalone duplicates"):** every memo gets its own standalone YouTube video **plus** a YouTube Short. Never click Verify.

## Tailscale network rule (standing, 2026-12-09)
All cross-host work (Mac Studio, MacBook Air, Mac Mini, Linux box) uses the existing Tailscale identity already signed in on the Mac Studio (DELACRUZ tailnet). Never create new Tailscale accounts, auth keys or logins. Shells on the Studio inherit the existing tailscale0/utun interface; invoke the Studio's tailscale CLI (/Applications/Tailscale.app/Contents/MacOS/Tailscale) for status and peer addressing. If Tailscale is down or signed out, report it to Edgar instead of re-authenticating.
