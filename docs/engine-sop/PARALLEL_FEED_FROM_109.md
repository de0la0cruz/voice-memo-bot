# Parallel feed from memo 109 (design only — not started)

Owner call 2:50–2:54 PM ET, 25 Nov 2026 (America/Detroit). Mini `driver2` stays stopped until the other worker rebuilds memos 109–134 (random picture-or-video, random unposted-catalog order, nudity bans, even spread) and swaps `~/tmp/vm-posts/codex/queue2.txt`. Do not remove the Mini STOP or start this feed until that swap is confirmed.

## Goal

From 109 on, each memo goes out in parallel to:

- X @pornotheologist
- Instagram @pure_atheologist
- Instagram @edgar.dela.cruz
- Facebook AntiGod NotGod page only
- Truth Social @daidalos (thread long captions)

Threads @pure_atheologist stays on the Mini lane as today unless the owner says otherwise. Bluesky and YouTube stay on their 7:10 PM ET routines, not this lane.

## Why three machines

Each Chrome can run only one posting session at a time.

- **Mini** (`ec55850d`): existing `driver2` / `mNNN` run — X, IG @pure_atheologist, and Threads, in that job.
- **Box**: IG @edgar.dela.cruz via computer-use (already signed in). Do not steal this Chrome for other platforms.
- **Studio** (`46e57831`): Facebook page and Truth Social. These two cannot share Chrome. Use them in parallel with Mini and the box, but not with each other. Post Facebook first, then Truth, for the same memo if both are waiting. A second Chrome user-data-dir for Truth would be needed for true same-machine FB+Truth overlap; do not create that unless asked.

## Pack contract (what the rebuild must emit per memo)

One pack, same 1080p video (new photo or video rules, no banned nudity), plus captions:

- `x.txt` — full verbatim (Mini X)
- `ig.txt` — IG caption (truncate with "et cetera" only when over the 2200-char rule; remainder goes to first-comment later)
- `fb.txt` — full verbatim (Studio Facebook)
- `partNN.txt` — Truth thread parts (existing `split_thread` / 500-char rule)
- `vmNNN.mp4` — the rebuild media

Same video file is used on every platform for that memo.

## How each lane is fed (alongside Mini)

When a rebuilt memo `N` is ready and has been appended to Mini `queue2.txt`:

1. **Mini** — `driver2` already consumes `queue2.txt` (POS URL). No change to that path after the STOP is cleared.
2. **IG @edgar.dela.cruz (box)** — stage `/workspace/ig-edgar-catchup/posNNN/{video.mp4,caption.txt}` from the same pack (`ig.txt` as `caption.txt`). A box computer-use job posts it. Do not wait for Mini to finish before staging; posting can start as soon as the package is on the box.
3. **Facebook page (Studio)** — copy `vmNNN.mp4` + `fb.txt` into `~/tmp/vm-posts/codex-fb/batch/posNNN/` and append `N` to `frontier_live.txt`. The existing `driver_fbfrontier.sh` (already in watch mode) posts to AntiGod NotGod only. If a Truth computer-use job is live, wait until it finishes (or pause Truth with STOP after the in-flight memo) before the frontier run takes Chrome.
4. **Truth (Studio)** — copy parts + video into `~/tmp/vm-posts/codex-truth/batch/posNNN/` and append `N` to `queue.txt` (end of the file, so any older catch-up stays first). `driver_truth.sh` posts when Chrome is free. If Facebook is mid-post, Truth waits.

Start Mini, box IG edgar, and Studio Facebook as soon as the pack exists. Start Truth as soon as Studio Chrome is free. Do not type passwords; Truth is `vault_6194011` via secure fill only if a session drops. Stop that platform on any warning or block.

## Every-10-posts catch-up check

After every 10 memos that have been actually posted on Mini (X or IG pure — skips 16/91/99 do not count), pause new Mini starts long enough to reconcile, or run the check in parallel without starting the 11th if any lane is behind.

Check `/workspace/voice-memo-posts/posted.jsonl` plus Mini `all_results.jsonl`, Studio `codex-fb/all_results.jsonl`, and `codex-truth/all_results.jsonl`.

For the last 10 posted memo numbers, and for the whole run since 109:

- A memo is complete only when it has a POSTED permalink on X, IG @pure_atheologist, IG @edgar.dela.cruz, Facebook AntiGod NotGod, and Truth @daidalos (and Threads, if still in the Mini job).
- If any of those is missing, queue a catch-up on the lagging machine only (box package, `frontier_live.txt`, or Truth `queue.txt`) before treating the batch as clean.
- Do not let any one of those five (six with Threads) drift more than 10 memos behind the leader. If it does, hold Mini at the next memo until the lag is closed, unless the lag is a platform already STOPped for a warning.

Write a short `CATCHUP_CHECK.md` (or a jsonl line) with the 10 numbers, per-platform missing list, and whether posting may continue.

## What not to do until the rebuild swap

- Do not remove `~/tmp/vm-posts/codex/STOP` on the Mini.
- Do not start `driver2`.
- Do not post 109–134 from the current `queue2.txt` packs (those are the pre-rebuild builds).
- After the swap is confirmed, lift STOP and start this feed on the new queue order, not catalog order.
