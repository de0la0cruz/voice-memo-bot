# Passage Studies 69: narrated release kit (2026-12-06)

69 original vertical micro-essays (Spinoza, Derrida, Artaud, Benjamin's *Arcades Project*). Media,
captions and subtitles live in iCloud Drive `Passage Studies 69/`; this folder holds the posting kit.
Rebuild it any time: `python3 -I scripts/passage_studies_kit.py`.

## What Edgar asked for (2026-12-06)

Post all 69 to nine destinations, voiced with ElevenLabs, animated with images from the Apple Photos
album **Collage**, with the transcript as the caption up to each platform's length limit (local
Ollama where it helps).

| Destination | Caption used |
|---|---|
| YouTube Podcast (playlist "Passage Studies") | long |
| Apple Podcasts (independent show "Passage Studies") | long |
| Spotify for Creators (show "Passage Studies") | long |
| X @pornotheologist | long (the account is verified, so long posts are allowed; `x` ≤ 280 kept as a fallback) |
| Facebook AntiGod NotGod | long |
| Instagram @edgar.dela.cruz | long |
| Instagram @pure_atheologist | long |
| Bluesky edgarinthemoment.bsky.social | `bluesky` (≤ 300) |
| YouTube Shorts @Daidalos_Zeus | long; title from `youtube_title` (≤ 100) |

Sign-ins are never recorded in git.

## Files

- `episodes.json`: per episode, the title, the transcript (= ElevenLabs narration script, with its
  SHA-256), the YouTube title and the three captions. Long captions are never cut. X and Bluesky
  captions are cut at a word boundary with "…" (X: 69 of 69 cut; Bluesky: 67 of 69 cut).
- `queue.json`: 621 placements (69 × 9). Two already exist from the music-only v1 films
  (001 on Instagram @pure_atheologist and Facebook). They are marked `posted_v1_music_only`:
  do not repost them. Everything else is `needs_render_v2`.

## v2 render (narrated) — spec

1. **Voice:** ElevenLabs (Creator plan, signed-in Chrome on the rendering host, no API key in git),
   English. Per `docs/SOP-ELEVENLABS-VOICE.md`, the voice's gender must be named by Edgar before
   any clip is generated. Script = `narration_script`. Record per clip: date, voice, gender,
   language, script SHA-256 and output SHA-256 (append-only).
2. **Picture:** images from the Photos album **Collage**, slow pan and zoom behind the episode's
   title and text panels; 720 × 1280, 24 fps, H.264 + AAC. Run the photo-pool safety checks first
   (`docs/engine-sop/PHOTO_POOL.md`: NudeNet and an ID scan for numbers and names). The memo 119
   incident is why.
3. **Sound:** the voice over the original composed score, with the score ducked under the voice.
4. **Podcast audio:** an AAC `.m4a` of the same mix for Spotify and Apple; YouTube Podcast takes the MP4.
5. **Check:** full decode, duration, audio level, and one sample frame per panel before an
   episode becomes `ready`.

## Posting rules

- Strict order 001 → 069; one browser driver at a time; never two drivers in the same Chrome or on
  the same account at once (the voice-memo lane posts to the same accounts).
- Before every submission, check the account for an earlier upload of that episode. An unknown
  outcome is reconciled, never retried.
- Record each live permalink in `queue.json`, in iCloud `Passage Studies 69/PUBLICATION.jsonl`, and
  on Cosmos.
- Stop an account at its provider limit (YouTube's daily upload cap is shared with the voice memos)
  and continue the others.

## Languages and voices (Edgar, 2026-12-06)

Narration alternates female and male voices (young, playful, ironic; best-quality ElevenLabs
voices) and splits evenly across English, French and Italian:
`lang = [en, fr, it][(n-1) % 3]`, `voice = [female, male][(n-1) % 2]` — 23 episodes per language.
`translations.json` holds the French and Italian titles, panels and reading references; on-screen
text, narration and captions all use the episode's language.

Render: `scripts/passage_render_v2.py` (runs on the Air in `~/passage-render` with a Pillow/NumPy
venv and Homebrew FFmpeg). Photo screen: `scripts/passage_ocr_flag.swift` (macOS Vision OCR flags
digit runs, `@`, and text-heavy images), then a visual review before a photo is approved.

## WRITE_FORWARD: narration provider switched to ChatGPT (2026-12-06)

Episode 001 was voiced with ElevenLabs (voice Yuria). ElevenLabs downloads were then blocked in Chrome
and no API key was set, so Edgar switched the rest to ChatGPT: "just use ChatGPT ... read it out loud,
screen record that, use it as an audio". Episodes 002–069 are ChatGPT Read Aloud takes, keeping the
same language and gender rotation.

| Language · gender | ChatGPT voice | Episodes |
|---|---|---|
| English · female | Juniper | 7, 13, …, 67 (001 is ElevenLabs Yuria) |
| English · male | Breeze | 4, 10, …, 64 |
| French · male | Rivage | 2, 8, …, 68 |
| French · female | Aube | 5, 11, …, 65 |
| Italian · female | Tonada | 3, 9, …, 69 |
| Italian · male | Faro | 6, 12, …, 66 |

ChatGPT has no Italian voice; the Spanish (Argentina) pair Tonada and Faro read the Italian text.

How a take is made (on the Air, in a temporary chat): ChatGPT is asked to repeat the episode text
unchanged; the reply is checked against the source text; Read Aloud plays it, and the page records the
player's own audio stream (MediaRecorder, Opus). Every take's median pitch is checked against the
episode's gender. `~/passage-render/voice/ingest_chatgpt.py` converts the takes to MP3 (-16 LUFS) and
writes one `narration-production/v1` record per episode: voice, pitch check, source-script, spoken-text,
capture and output SHA-256, and the provider switch. The captions' disclosure line names the provider
per episode (`narration_provider`, `narration_voice` in `episodes.json`).

## Status (2026-12-06 11:45 ET)

- **Narration:** 69 of 69 (001 ElevenLabs, 002–069 ChatGPT), each with a provenance record on the Air.
- **Films (v2):** 720 × 1280, 24 fps, H.264 + AAC, voice over the v1 score at 0.18; MP4 and M4A per
  episode in iCloud `Passage Studies 69/films-v2/`. Each film runs 2.2 s longer than its narration
  (0.6 s lead-in, tail fade). Upload copies under 10 MB (x264, CRF 20) are in `~/passage-render/out/upload/`
  on the Air, for the browser upload tool's 10 MB limit. `queue.json` marks an episode `ready` once its
  v2 film is in iCloud.
- **Posting:** nothing posted yet. On the Air's Chrome, X, Facebook (AntiGod NotGod), Instagram
  @pure_atheologist and YouTube (channel "Edgar de la Cruz") are signed in, but the Studio's
  voice-memo lane is posting to those same four accounts every few minutes, so this lane waits for it
  (one driver per account). Bluesky, Spotify for Creators and Instagram @edgar.dela.cruz need Edgar's
  sign-in on the Air; the YouTube Shorts channel Daidalos Zeus is not selected; Apple Podcasts waits
  for Edgar's Apple sign-in and Podcasters Program confirmation.

## Status (2026-12-06 09:30 ET, superseded by the sections above)

Kit built. Not started: the v2 render (needs the voice gender, a host with FFmpeg, Pillow and
NumPy, the Collage album, and the ElevenLabs session) and posting (the only connected Chrome is the
Mac Studio's, which the voice-memo lane is using). Apple Podcasts also waits for Edgar's Apple
sign-in and Podcasters Program confirmation (as RP-P0a in the Rhizombics app).
