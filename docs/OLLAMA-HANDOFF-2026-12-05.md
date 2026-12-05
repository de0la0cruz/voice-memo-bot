# Ollama handoff — voice-memo posting run (2026-12-05, write-forward)

Edgar, 2026-12-05 ~1:15 PM ET: "Through the terminal on my computer, please transfer all context and the immediate critical path and what you're doing, and make sure it's ledgered and documented back to Ollama at the highest parameter, highest weight, and best and largest model that Ollama has on the studio. But in transferring it to Ollama, steer it and use your tools where it lacks tools, and therefore be that which serves it rather than that which hinders it."

## Roles

- **Planner / steerer: Ollama `llama3.3:70b-32k`** on the Mac Studio (70B parameters, 42 GB, 32k context: the largest and highest-parameter model installed; `llama3.3:70b` is the same weights with a shorter context). Ollama reads this file and the live state, and decides the next steps.
- **Hands: Claude Code (Opus 5.5)** in the Claude desktop app on the Studio. Ollama has no browser, no file upload and no posting access, so Claude carries out each step Ollama picks through the Claude in Chrome extension (Edgar's real Chrome, Default profile "Edgar"), YouTube Studio, Bash, and the ledger scripts. Claude writes the result of every step back so Ollama sees it on its next turn.
- **Loop:** `scripts/ollama_steer.py` (runs in a visible Terminal window). Each turn it builds the live state from the ledgers, asks Ollama for the next steps as JSON, checks every step against the pre-flight guard and the spacing rules, prints it, and appends it to `ledger/ollama-steer.jsonl` and `execution-log.md`. Claude appends `executed` / `failed` rows to the same ledger with `scripts/ollama_steer.py done ...`.
- Why Ollama was not used before: in this session Ollama was used only for the separate "run both models on a folder" task. The posting lanes were driven by the Grok CLI and the Codex CLI (both out of credit on 2026-12-05: Grok 402, Codex until Dec 10), then by Claude by hand. From now on Ollama steers.

## The standing request

Post the next 100 voice memos from memo 159 onward to: X @pornotheologist, Facebook page AntiGod NotGod, Instagram @pure_atheologist and @edgar.dela.cruz, Bluesky @edgarinthemoment, YouTube @Daidalos_Zeus (from the last voice memo on that channel onward), the same way earlier memos were posted. Keep track in the Cosmos BFT chain. Update the git tree, commit and push with each post. Post in parallel across platforms. Prefer existing videos on the Studio drive over making new ones (every memo through 260 already has a pack). Record in every ledger where each video came from and where it was posted from.

## Rules (from SOP.md, the engine SOPs and Edgar's corrections)

1. **Speech-only memos.** Only memos with real speech are posted (poetry and repetition count).
2. **Captions verbatim.** Word-for-word transcript plus "Voice memo, <date>." Never a summary, no hashtags. Instagram cut at 2,200 with "et cetera"; YouTube description cut at 5,000 with "et cetera"; X one long post; Facebook a Reel with the full caption.
3. **Never show** Lionel, Samantha, Christine Stevens, Judge Tricia Dare, Joy Dominick. Held memos stay held on every platform. No nudity.
4. **Holds / skips** (pre-flight refuses them): 16, 91, 99, 119; gaps 141, 155; SOP §4 visual holds 166, 169, 170, 176 (duplicate of 175), 180, 187, 202, 205, 217, 219, 220, 222, 223, 225, 231, 240, 242, 244, 257, 258 (some are platform-specific; always run the pre-flight).
5. **Spacing:** X, Facebook, Instagram at least 8 minutes between posts on the same account; YouTube at least 10 minutes; Bluesky per engine.
6. **YouTube: Public, always** (SOP.md §10, Edgar 2026-12-05). Title "<catalog title> — Voice Memo N" (≤100 chars). Description verbatim + date. Not made for kids. Videos of 3 minutes or less are reframed 16:9 so YouTube files them as regular videos, not Shorts. Never click Verify; a verification or daily-limit prompt means STOP for the day.
7. **Every post is verified** (newest post on the profile before posting = no duplicate; after posting, the video plays and the caption matches) and then **recorded**: engine `state/results.jsonl`, `data/vm-posting-audit.jsonl` + `docs/VM-POSTING-AUDIT.md`, the Chaucer copy, `run100.jsonl`, commit + push, Cosmos cycle. Every row carries provenance: `posted_from`, `video_path`, `video_source`, `photo_uuid`, `source_audio`.
8. **Security:** never type a password, never extract cookies or tokens, never force-push, never delete (write-forward only; archive by renaming), never touch `AG_NG_GITHUB_TOKEN`, never write to iCloud from a posting lane. Never drive the other automation Chromes on the Studio (ports 9334 and 9335).
9. **Out-of-order or outside posts** seen on an account are logged as `observed_external_post`, never claimed.

## State at handoff (2026-12-05 ~1:15 PM ET)

| Platform | Last posted | Next ready | Notes |
|---|---|---|---|
| X @pornotheologist | 184 (1:10 PM) | 185 | via Claude in Chrome |
| Facebook AntiGod NotGod | 184 (1:05 PM) | 185 | via Claude in Chrome |
| IG @pure_atheologist | 177 (1:08 PM) | 178 | via Claude in Chrome |
| YouTube @Daidalos_Zeus | 164 (1:11 PM) | 165 | Public from now on |
| Bluesky @edgarinthemoment | 221 | 224 | daily video quota used up (401 `daily_vid_limit_exceeded`); the Terminal lane re-checks every 30 min and resumes itself |
| IG @edgar.dela.cruz | — | 159 | **blocked: not signed in on the Studio Chrome; Edgar must sign in himself** |
| Threads, Truth Social | — | — | stopped (STOP files), not in this request |

YouTube visibility correction in progress at handoff: memos 159–164 switched to Public; the 155 earlier voice-memo uploads (memos 1–158 minus holds, plus 195/252/254) are being switched to Public by bulk edit, matched by video id. Not switched: the superseded memo-160 Short `iPFrPcluyJ8`, and the private non-voice-memo videos on the channel.

## Immediate critical path

1. Finish the YouTube Public bulk switch; append one `visibility_change` row per video to the audit ledger; commit + push.
2. Keep the four Chrome platforms moving in parallel, each at its own spacing: X 185, Facebook 185, IG pure 178, YouTube 165 (Public), then onward in catalog order through the pre-flight.
3. Bluesky resumes by itself when the quota frees; watch the Terminal lane.
4. IG @edgar.dela.cruz starts at 159 the moment Edgar signs in on the Studio Chrome.
5. A driver for unattended Chrome posting (Grok/Codex out of credit) is the open engineering item; until then each Chrome post needs Claude's hands.

## What Ollama returns each turn

JSON only:
`{"steps":[{"platform":"x|facebook|instagram_pure_atheologist|instagram_edgar.dela.cruz|youtube|bluesky","memo":185,"action":"post|wait|skip|investigate","not_before":"1:18 PM","why":"..."}],"risks":["..."],"note":"..."}`
The loop drops any step the pre-flight refuses or that breaks spacing, and says why.
