# Voice-memo posting audit (from 2026-12-04 GO)

Append-only. Machine-readable: `data/vm-posting-audit.jsonl`. Copy filed forward-only into Studio `~/Desktop/Chaucer/voice-memo-audit/`. A post is listed only with a verified live URL. Times are America/Detroit (ET).

## Session 2026-12-04 (Edgar GO 7:59 PM ET)
- 8:16 PM ET — Memo 119 rebuilt: whole frame blurred (the still was a Social Security card showing the number and an excluded person's name). ID scan CLEAN; 0 frames with a 2+-digit token (205 frames); 0 frames with the name.
- 8:20 PM ET — Memos 203 (Collage art) and 208 (Edgar portrait) packed; ID scan CLEAN.
- 8:22 PM ET — Silence check 109–215: none skipped.

### Already-live memo 119 posts that show the card (NOT deleted; for Edgar/GbotAR0 to decide)
- X: https://x.com/pornotheologist/status/2125907907778637933
- Facebook: https://www.facebook.com/reel/3275463982648979
- IG @pure_atheologist: https://www.instagram.com/pure_atheologist/reel/DgM9IKWs3pQ/
- Bluesky: https://bsky.app/profile/edgarinthemoment.bsky.social/post/3n37iry64a42r
- Truth Social: https://truthsocial.com/@daidalos/posts/117682384713929884

## Posts (memo · platform · live link · time ET)
(none yet this session)

### 8:23–8:27 PM ET — BLOCKER: posting adapter has no Codex credits
- First live run (memo 159 → X) through the AGNG Posting app's `codex_chrome` adapter failed before touching Chrome: "You've hit your usage limit … try again at Dec 10th, 2026 7:07 AM." **Nothing was posted.**
- The app auto-wrote `state/control/STOP_x`; a correction row (FAILED, not posted) was appended to `state/results.jsonl` after the app's UNCERTAIN row.
- Every Chrome platform (X, Facebook, both IGs, Threads, Truth, YouTube) uses this adapter, so all browser posting waits on Codex credits or a different sanctioned driver. Bluesky (API adapter) is separately under `STOP_bluesky`.
