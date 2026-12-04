# SOP — ElevenLabs AI Creator Voice (standing, 2026-12-03)

Source: Edgar de la Cruz, group-chat instruction 2026-12-03 (America/Detroit): "from now on all voices use female/male voices, French or English as specified, from ElevenLabs AI. I have a Creator-level subscription; use it through Chrome to make voices for all videos and podcasts moving forward."

## Rule
1. **Generated voiceover** — every generated video or podcast voiceover (AGNG/Spark text-to-video, narrated posts, podcast intros/outros, narrated or generated episodes) uses **ElevenLabs AI**: Edgar's **Creator** subscription, operated **through Chrome** (signed-in session on the host that renders; never extract cookies/tokens, never type or store the password, no API key in git).
2. **Voice choice** — **female or male, French or English, as specified** per job. If a job does not specify gender/language, ask Edgar (or the requesting lane) before generating; do not guess.
3. **Replaces** the older macOS **Daniel** TTS (`say`) rule for AGNG/Spark text-to-video and any generated podcast/video audio (CONTEXT-FORK.md §3 "Daniel voice"). The old rule stays in history; this SOP supersedes it going forward (write-forward, nothing deleted).
4. **Exception — Edgar's own voice memos** (all memos, incl. the Poetic Voice Memos from `109+`): keep **Edgar's original recorded voice**. Do **not** re-voice a memo unless Edgar explicitly says so for that memo. Memo captions stay the verbatim transcript.
5. **Spanish/other text** stays verbatim; only French and English are generated voices unless Edgar specifies otherwise.
6. **Credentials/limits** — Creator plan has a monthly character quota; check the remaining quota in Chrome before a batch; if it runs low, stop and report (never switch silently to another TTS engine).
7. **Provenance** — record per generated clip: date, voice name, gender, language, source text hash, output file SHA-256 (append to the lane ledger; never overwrite rows).
8. **Config** — `data/voice-config.json` carries these defaults; `python3 scripts/vmb.py voice` prints them.

## Applies to
All apps on all hosts (Studio, Mini, Air, box): voice-memo-bot, edgars-life-feed, AGNG Posting, Spark capsules, podcast lanes, GbotAR0 apps. Each app/lane records this SOP in its own SOP/MO/Master Task List/memory/git tree (write-forward).

## Status
Integrated in `voice-memo-bot` (this file, `SOP.md` §8, `CONTEXT-FORK.md` addendum, `data/voice-config.json`) and `edgars-life-feed` (`SOP-VOICE.md`). No Chrome/ElevenLabs login was performed by this change.
