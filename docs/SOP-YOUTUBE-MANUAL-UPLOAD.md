# SOP — Manual YouTube upload for Edgar's Life episodes (2026-12-03)

Source: Edgar de la Cruz, Master Team 2, 2026-12-03 ~9:50 PM ET (America/Detroit). Edgar asked for a written manual YouTube video-upload process so Ollama / `./run.exe` can run it. This SOP describes the Chrome / YouTube Studio steps. It does **not** authorize any upload.

**Do not upload or publish anything** until the website is finished and Edgar says to start posting. This file is the process only. The planner (`scripts/yt_upload_plan.py`) emits a checklist and never uploads.

Related: `docs/engine-sop/sop/6-YouTube.md` (channel and "never Verify" rule). This SOP covers Edgar's Life episode videos only, not standalone Shorts and not a second copy of a memo already on the channel.

## Channel and playlist
- **Host:** Mac Studio Chrome (voice-memo posting uses Studio Chrome; Aphorisms reels use the box).
- **YouTube Studio:** https://studio.youtube.com signed in to **@Daidalos_Zeus** (channel `UCu8m4hZOpTtpmazTa3WffRg`).
- **Playlist / podcast:** `PLRFPerr2wmFQ` — https://www.youtube.com/playlist?list=PLRFPerr2wmFQ
- **Feed (source of title and description):** https://de0la0cruz.github.io/edgars-life-feed/feed-video.xml (audio feed: `feed.xml`). The feed is marked `<itunes:explicit>true</itunes:explicit>`.
- **Local files:** prefer the pack or staging path on the checklist. Typical Studio pack path: `~/tmp/vm-posts/pack-more/batch/posNNN/vmNNN.mp4`. Typical staged episode: `~/Desktop/edgars-life-feed/build-notes/vstage/edgars-life-vmNNN.mp4`.

## Before each batch
1. Confirm Edgar has authorized posting (website done; this lane is third in the files → website → posting order). If not, stop after the checklist.
2. Run the planner (does not upload):
   `python3 scripts/yt_upload_plan.py --n 10`
   or the play command `./run.exe vmb.yt.upload-plan` (Ollama at `http://127.0.0.1:11434`; then run the script it names).
3. Read the checklist. Skip any row marked HOLD (91, 99, 119; also 141 and 155 until the website and file copies are done). Check the historical ledger and the current posting audit for a regular YouTube video URL. If the video is already public, verify its title, full recording and existing playlist membership. Use the existing video to fill missing podcast membership in Studio when approved for that episode. Do not edit the ledger from this SOP.
4. Confirm each file path exists and plays locally. If the path is missing, stop that row and report it; do not substitute a different memo.

## Upload steps (YouTube Studio in Chrome)
Do these only when posting is authorized. One episode at a time, catalog order, from the checklist.

1. Open **Chrome on the Mac Studio**. Go to https://studio.youtube.com. Confirm the account is **@Daidalos_Zeus**. If it is not, stop and say so; do not switch accounts by typing a password (use the existing signed-in session only).
2. Click **Create** → **Upload videos**. Choose the checklist **file path**. Wait until the file is attached. Do not close the tab.
3. **Title:** paste the checklist title (from the feed; catalog title, ≤100 characters). Do not rewrite it.
4. **Description:** paste the checklist description (from the feed, verbatim, ≤5,000 characters). Do not add links or hashtags that are not already in the feed text.
5. **Playlist:** add **PLRFPerr2wmFQ** (Edgar's Life). Do not create a second podcast playlist.
6. **Audience:** select **No, it's not made for kids**.
7. **Explicit / age:** under **Show more**, mark the video as **age-restricted (adults only)** / mature when that control is present, to match the feed's `<itunes:explicit>true</itunes:explicit>`. Do not mark it as made for kids. Do not touch monetization or paid-promotion settings unless Edgar asked.
8. **Visibility:** Public, once processing will start — and only if posting is authorized. If it is not authorized, do not click Upload or Publish; cancel and leave no draft you did not already have.
9. **NEVER click channel Verify**, or any phone / identity / government-ID verification, or any "unlock more features" verify button. If YouTube asks for verification or shows a daily upload limit, treat it as RATE_LIMITED: **STOP**, do not retry, report and wait for the next day (or for Edgar).
10. After Upload, wait until processing starts. Copy the `youtu.be` (or studio) URL. Do not append it to `data/posted-memos.json` from this SOP; ledger appends follow `vmb.ledger.append` after a live playback check, and only when posting is authorized.
11. If any warning, block, captcha loop, or unexpected verification appears, stop the rest of the batch and report.

## Planner (no upload)
`scripts/yt_upload_plan.py` reads the video feed and `data/posted-memos.json` and the current posting audit, then prints the next N not-yet-on-YouTube episodes: memo number, file path, title, description, playlist id, and hold flags. It never calls YouTube, never opens Chrome, and never writes the ledger.

## Status
Written 2026-12-03 ~9:55 PM ET (America/Detroit). No YouTube or social post was made while adding this SOP. No channel Verify was clicked.

## 2026-12-05 — Visibility rule restated (Edgar, write-forward)
Step 8 stands: **Public**. Never leave a voice-memo upload Private or Unlisted. Edgar: "They should be public ... and all future videos." See `SOP.md` §10.

## December 11 playlist and caption check

The channel’s Podcasts tab links *Edgar’s Life* to [the public 155-episode playlist](https://www.youtube.com/playlist?list=PLRFPerr2wmFQ). The December 3 checklist named a URL that now returns a missing-playlist notice. The current checklist checks recent upload receipts alongside the historical ledger. It prints the full transcript description when it fits and keeps the recording date when it has to cut the text at a word boundary.
