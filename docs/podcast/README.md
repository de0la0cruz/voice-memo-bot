# Podcast prep — Edgar's Life voice-memo episodes (PREP ONLY)

Status: **SPECIFICATION ONLY.** Nothing was generated on ElevenLabs, nothing was uploaded or posted, no account was signed in or changed by this work. Not GREEN, not LIVE.

Ask: Edgar, 2026-12-04 2:45 PM ET via GbotAR0 — start the voice-memo podcasts using the confirmed ElevenLabs voice (Creator tier, via Chrome on his Macs).

## What is here
- `EPISODE-INVENTORY.md` — 16 proposed episodes (143 memos, about 6.6 hours of memo audio) in catalog order, with memo numbers, lengths and Studio source-audio filenames.
- `scripts/ep01..03-elevenlabs-script.md` — intro, segues and outro text for episodes 1–3. The body of every episode stays Edgar's original memo audio.
- `../../data/podcast-episodes.json` — machine-readable plan (episodes, memos, excluded memos, script SHA-256).

## Rules carried over
- `docs/SOP-ELEVENLABS-VOICE.md`: generated narration = ElevenLabs Creator via Chrome, never extract cookies or tokens, no API key in git. Edgar's memos keep his original voice (rule 4). Female/male and French/English must be specified (rule 2).
- `docs/NARRATION_POLICY.v1.md`: record model, settings, script SHA-256 and output SHA-256; AI disclosure stays with the production record (the outro says the intro and transitions are AI narration). Check remaining credits in Chrome before every batch.
- Existing posted memos are not re-posted. This plan makes new episodes only; publishing to Spotify, Apple Podcasts and YouTube needs Edgar's go (see MASTER-TASK-LIST VMB-EL-01 and VMB-EL-02).
- Memo 119 and the other held or failed-QA memos are excluded (listed in the JSON). Content naming people on Edgar's exclusion list was screened for in the transcripts of every included memo; none matched.

## Decisions needed before generating audio
1. Voice(s): name and gender for the narrator (single voice, or a female/male duet), and language (scripts are drafted in English; several memos are French, Spanish or German, so the titles may need a pronunciation pass).
2. Whether the show name "Edgar's Life" and the AI-disclosure line in the outro are right.
3. Whether explicit-language warning in the intro stays (the feed is already marked explicit).
4. Go for ElevenLabs generation in Chrome; the browser-owning agent or Edgar signs in and refreshes the credit count first. Estimated script text for all 16 episodes is about 15,500 characters, so credits are not the limit.

## Assembly (after the narration clips are generated and reviewed)
For each episode: INTRO clip, then for each memo its SEGUE clip followed by the untouched memo audio from the Studio Recordings folder, then the OUTRO clip. Export on the Studio only (never stage media on the Mini; keep its 5 GB free floor). Hash every clip and the final episode file and append to the lane ledger.

## 2026-12-04 5:33 PM ET addendum: video podcasts + Apple direct upload
Per Edgar: Apple is direct upload only (paid Podcasters Program, no RSS for Apple); every show keeps the same name and episodes on YouTube, Spotify and Apple; episodes are video (mp4) wherever allowed. Edgar's Life stays a separate show from AntiGod NotGod Rhizombics (6842717667). See `docs/SOP-PODCAST-VIDEO-DIRECT-UPLOAD.md`, `data/podcast-episodes.v2-video.json`, `data/podcast-upload-status.json`. HOLD until Edgar's explicit go per platform.
