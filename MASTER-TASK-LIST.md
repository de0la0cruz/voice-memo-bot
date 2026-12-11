# Voice Memo Bot — Master Task List

Dated 2026-12-03 (America/Detroit). Write-forward lane list. This document does not claim GREEN or LIVE and does not authorize posting.

## Cloudflare rhizome control room (2026-12-03)

| ID | Task | Status | Notes |
|---|---|---|---|
| VMB-CF-01 | Publish public-safe `registry-entry.json` (name, slug, group `group/02-independent-bot-apps`, repo URL, playcard ids 53–68 / 109 / 110, pointer metadata, ledger-derived status counts only) | Open (draft in tree; hub ingest pending) | `commit` field is filled by GbotAR0 after this lands on `main`. Never put paths, memo content, or secrets in the public registry. |
| VMB-CF-02 | Document box heartbeat systemd unit + `state/LAST_EDGE.json` schema (template only) | Open (templates in tree; service not installed) | See `docs/vmb-heartbeat.service.example` and `state/LAST_EDGE.json.example`. Do not enable systemd or launchd from this lane unless Edgar explicitly asks and the change is local and trivially safe. Cadence: 5 minutes. |
| VMB-CF-03 | Expose `vmb.status` summary fields for the hub `/app/voice-memo-bot` page | Open (fields drafted in `registry-entry.json`; page wiring blocked on hub) | Counts from `data/posted-memos.json` only: catalog total, posted on ≥1 platform, last sequential posted, next in order. No personal content, no paths. |
| VMB-CF-04 | Await hub deploy and domain confirmation | Blocked on GbotAR0 + Edgar | Domain prefer `edgaraiapps.com` (one domain, one project folder). LIVE only once the domain is confirmed and all four host heartbeats report. This lane never invents LIVE. |

## Existing open items (unchanged; still blocked or pending Edgar)

| ID | Task | Status | Notes |
|---|---|---|---|
| VMB-EL-01 | Edgar's Life — Spotify for Podcasters / Apple Podcasts Connect submission | Pending codes | Earlier Spotify 8-digit codes expired after the submit page reset; do not request a fresh code until Edgar is present and asks. |
| VMB-EL-02 | YouTube podcast publish for Edgar's Life (after processing) | Pending | YouTube posting remains STOP in the engine; no publish until Edgar says go and processing is complete. |
| VMB-BS-01 | Bluesky ledger append for memo 1 (1 vs 171 / 57 vs 58 discrepancy) | Open | Memo 1 ("The Metrics Of Brené Brown") has a POSTED_BROKEN Bluesky post from early Nov 24 hand-posts; repo ledger still lists it queued. Do not repost. Append a corrected ledger row rather than editing. |
| VMB-MN-01 | Mini packs for memo 159+ | Blocked / pending | Next in-order memo is 159 "Discourse on western civilization". Respect the Mini 5 GB free floor; lean only. No pack/post until Edgar lifts the Nov 26 pause and disk headroom is confirmed. |
| VMB-SI-01 | Facebook and Truth Social sign-ins | Blocked on Edgar | Facebook Advanced Protection STOP; Truth Social sign-in needed. Do not start a sign-in in a group chat or hand over a host for someone else to finish. |

## Standing rules for this list

- Write-forward only: zero deletions, no overwrite of existing content, no force-push.
- Never touch `AG_NG_GITHUB_TOKEN`, Claude credentials, or Cloudflare secrets from this lane.
- Do not touch `ledger/cosmos_chain.jsonl` from this lane (GbotAR0 appends ledger blocks).
- SOP-Parallelism (disjoint repos/hosts, 4–6 concurrent workstream cap) honors Edgar's "100 agents / 1000 sub-agents" ask without literal fan-out on this repo.

## Update 2026-12-05 10:40 AM ET (append-only; earlier rows above left as written)

| ID | New status | Evidence |
|---|---|---|
| VMB-BS-01 | Done: correction row appended | `data/vm-posting-audit.jsonl` event `ledger_correction` (memo 1 Bluesky = POSTED_BROKEN, URL recorded, do not repost). |
| VMB-MN-01 | Pause lifted by Edgar | `data/vm-posting-audit.jsonl` first row: "Edgar GO 7:59 PM: resume from memo 109 onward on all platforms" (2026-12-04). Posting has since reached memo 172 to 173. Mini 5 GB disk floor still to be checked on the Mini itself. |
| VMB-SI-01 | Still blocked on Edgar, wider than before | 2026-12-05 6:49 AM blocker: Chrome Profile 1 is signed out of Facebook, X and Truth Social; posting of 172/173+ on those is paused until Edgar signs back in. |
| VMB-EL-02 | Still waiting on Edgar's go | YouTube publish stays STOP until Edgar says go. |
| VMB-CF-01 to CF-04 | Unchanged | Hub ingest, heartbeat install and domain confirmation still wait on GbotAR0 and Edgar. |

## Update 2026-12-07 1:20 PM ET (append-only; earlier rows above left as written)

| ID | Task | Status | Evidence |
|---|---|---|---|
| VMB-RUN-21-50 | Post rounds 21–50: X, Facebook, Instagram @pure_atheologist and YouTube, one memo each per round, each post passing the five checks (SOP §13) | In progress. Rounds 21–29 are done: 36 posts, all PASS. Rounds 30–50 are next. | Results ledger rows marked "round N; … PASS"; `data/vm-photo-ledger.jsonl` (0 repeats). |
| VMB-PH-02 | Widen the fresh-photo pool so rounds 30–50 can post | Done. Edgar approved it 2026-12-07. Rounds 29–50 are planned. | SOP §13: 30 near-miss photos looked at and approved; 1,186 figure artworks re-screened; shortest side 720 px. Two widened artworks were rejected at full size. |
| VMB-YT-03 | YouTube descriptions over 5,000 characters lost their date line | Fixed 2026-12-07. Only the body is cut; "Voice memo, <date>." is kept. | Memo 200 is live with its date. |
| VMB-IG-02 | Instagram @edgar.dela.cruz posting | Blocked on Edgar, who must sign in. Agents never type passwords. | — |
| VMB-YT-174 | YouTube 174 draft that reused a picture | Stays an unpublished draft. Agents never delete it. | SOP §11. |

## Voice Memos critical path · December 10, 2026

Resume by filling gaps in existing memos. Memo 1, *The Metrics Of Brené Brown*, is first. The current selection window contains 25 memos. Twenty-one passed the transcript screen, and memos 12, 21, 22, and 23 are on hold.

| Work | Current state |
|---|---|
| Reconcile Spotify before another upload | All 155 memo numbers and episode IDs in the publisher receipts matched videos marked Published in the Edgar’s Life creator dashboard. The main podcast ledger now includes all 155. Episodes 1–155 span memo numbers 1–254. |
| Prepare Apple audio | The Studio has 21 full-length MP3s in the private Apple direct-upload folder. The files passed full decoding and match the SHA-256 values in the selection-window manifest. |
| Prepare the first YouTube Short | Memo 1 has a local 1080 × 1920, 3:00 export from the opening of the catalog recording, with timed captions and a full dated description. The separate YouTube podcast video already has a receipt. |
| Resume publishing | Apple Podcasts Connect requested sign-in in Edgar’s Chrome profile today. The assigned posting session still needs approval for the audio-only Apple update and a verified Shorts upload route. The live posting check for memo 1 still blocks on Apple and Shorts after the Spotify reconciliation. |
| Preserve existing posts | Memo 1 already has two Bluesky posts with unavailable video streams. The existing decision holds both against reposting. Spotify lists 2:59 for memo 1. The catalog recording runs 3:18.677, and the older local feed cut omits closing speech. The full recording supplied the Apple MP3 and the Short excerpt. |

Latest posting receipts include X 239, Facebook 256, Instagram @pure_atheologist 235, Bluesky 246, Truth Social 171, and regular YouTube 233. These are per-account checkpoints. Some higher-numbered memos were published out of sequence.

[Podcast receipts](data/podcast-upload-status.json) · [Posting decisions](docs/protocol/EDGAR-DECISIONS.md) · [Posting audit](data/vm-posting-audit.jsonl)

### December 10 afternoon handoff

The next memo is **1, The Metrics Of Brené Brown**. Fourteen of the 25 memos now have both a verified full-length Apple MP3 and a verified, captioned YouTube Short. The 14 are **1–5, 8, 10, 11, 15, 17–19, 25 and 26**. Each Short has its own reviewed photograph. The window’s private handoff includes 225 existing post links across nine destinations. No new public post was made during this preparation.

| Item | Verified state |
|---|---|
| Holds within the window | The initial transcript screen held 12, 21, 22 and 23. Context review added 9, 13, 14, 20 and 24 for owner privacy review. Memo 6 has an uncertain opening word. In memo 7 the audio does not support the repeated transcript. These eleven stay out of publication. Memo 16 remains on its separate global hold. |
| Personal Instagram | Six reel links matched the dated captions for 114–118 and 210 on @edgar.dela.cruz. The December 5 reel for 210 advances the known account history. These six receipts still lack playback verification. [Memo 210](https://www.instagram.com/reel/DgkyolmSwTi/) |
| Threads and Spotify checkpoints | The last dated Threads posting entry is memo 158 on November 26. Threads also has older out-of-sequence receipts for 252 and 254. Spotify’s most recent reconciled upload was episode 155, memo 254, on December 10 at 3:44 a.m. Eastern. |
| YouTube | All 25 existing regular videos on @Daidalos_Zeus played through with audio. Both tracks matched the catalog runtime within 0.174 seconds for 24 of them. Memo 1 ends at 179.044 seconds. Comparing its public audio to the original confirmed that the last 19.6 seconds, including speech, are missing. No title among the channel’s 262 public Shorts matched this window. The publishing session still needs to check drafts and scheduled uploads. |
| Bluesky and Spotify | Twenty of 21 Bluesky streams checked played through. Memo 1 still has an unavailable stream and a standing no-repost decision. Of the 155 local source videos behind the Spotify receipts, 154 match the catalog runtime within one second. The exception is memo 1. |
| Memo 1 podcast correction | Two private video files, one each for Spotify and regular YouTube, restore the full 198.677 seconds with distinct reviewed photos. Both match all original audio packets. All 53 caption cues were checked, including the closing words at 3:14.72. The existing versions remain public. Edgar’s decision on issuing clearly labeled corrections is pending. |
| Next publishing action | Edgar completes the Apple Podcasts Connect sign-in and approves the audio-only change in the designated posting session. That session must verify its Shorts route, publish eligible missing versions, and record their public links and playback results. |

[Private handoff with each memo’s files and receipts](</Users/edgardelacruz/tmp/vm-posts/shorts-window-20261210/Posting handoff.md>)

### December 10 public playback follow-up

**Memo 1 has four shortened releases.** Public playback on Facebook, @pure_atheologist and regular YouTube stops near 2:59. Waveform checks matched those uploads to the opening of the 3:18.677 original, which has speech through 3:16. Spotify’s public player reports 2:59.002 and its publisher source is also cut short. The four full-length corrections are staged privately with distinct photos and every original audio packet. The originals remain public. Edgar’s decision on issuing additional corrections is pending. Personal Instagram and Threads already play the closing words.

| Account | What the receipts establish |
|---|---|
| Facebook | Both tracks played to the end for all 25 window reels and the December 10 checkpoint, memo 256. The one substantial runtime shortfall was memo 1. [Memo 256](https://www.facebook.com/reel/1762877888730324) |
| Instagram @pure_atheologist | All 25 window reels and checkpoint 235 played through. Memo 1 was the only substantially shortened recording. |
| Instagram @edgar.dela.cruz | The 25 window reels and six additional reels for 114–118 and 210 all played through. The 25 window audio tracks are within 0.21 seconds of their originals. [Memo 210](https://www.instagram.com/reel/DgkyolmSwTi/) |
| Threads | Both tracks played through for all 25 videos. All audio runtimes are within 0.116 seconds of the catalog. Checkpoint 158 has verifiable caption text, but the public embed did not offer its media. |
| Bluesky | Both tracks played through for 24 of the 25 window posts and checkpoint 246. The remaining memo, 1, has unavailable media and an existing no-repost decision. |
| X and Truth Social | X confirmed the author and post ID for 25 window posts and checkpoint 239 via its public embed. Their video playback remains unverified. Truth Social returned generic pages for 1 and 171 and HTTP 403 on its public status lookup. The recorded Truth Social receipts remain playback-unverified. |
| Spotify | All 155 public episode IDs and memo numbers matched the publisher receipts. Spotify reports video for each, and 154 runtimes match the catalog within one second. The one exception is memo 1. This was public player metadata. |
| YouTube Shorts | On the same channel and Chrome profile, a separate CERG chat published *The Last Ferry* through native YouTube Studio at 2:52 p.m. and verified it at 2:55 p.m. The Voice Memos posting session can use that workflow for its own route check. The CERG Short has its own series and receipt. [Live Short](https://www.youtube.com/shorts/CDApIqhOSp8) |

Live posting still waits for Apple sign-in, approval of the Apple audio-only change in the assigned posting session, and that session’s Shorts route check. No new Voice Memo was published in this follow-up.

## December 11 publishing checkpoint

The December 10 evening GbotV1 instruction sets memo 1 aside and calls for video on Apple Podcasts, Spotify and YouTube, with a separate YouTube Short. Fill missing destinations for previously posted memos one at a time. The overnight Spotify and Shorts uploads supersede the afternoon route status. [Publisher order](docs/podcast/SLOT-AUDIT-20261210.md)

| Destination | Current evidence and next work |
|---|---|
| Spotify | The overnight run finished at 1:17 a.m. Eastern with memo 239, adding 60 public video episodes. The ledger contains 215 distinct memo numbers and episode IDs. The native publisher has a private full-length package for memo 259, with its corrected French transcript and recording date. Memos 241 and 243 need transcript review. [Memo 239](https://open.spotify.com/episode/5JLuIhFnXiyhfKZYWlXVVI) |
| YouTube podcast | The channel’s Podcasts tab lists 155 episodes of *Edgar’s Life*. The checklist now points to the current playlist and omits all 155 previously uploaded feed episodes. There are 69 additional public regular videos with matching memo numbers and channel IDs outside that playlist. Review their existing video IDs for playlist membership, beginning with memo 159, and honor each memo’s holds. [Podcast playlist](https://www.youtube.com/playlist?list=PLRFPerr2wmFQ) · [Existing memo 159](https://youtu.be/zE0nT7RneR8) |
| YouTube Shorts | Twelve native public Shorts were verified through memo 26. YouTube classified the attempted Short for 11 as a regular video. Its existing upload awaits the owner’s decision. Memo 27 is held for contextual privacy. The native publisher has memo 28 staged with its complete dated transcript. [Memo 26 Short](https://www.youtube.com/shorts/v1k4Gwn6OFI) |
| Captions | Public episode descriptions match the posted copies on all 60 overnight Spotify videos and 12 Shorts. All 12 Shorts match the master transcript word for word. Only five Spotify copies match that master word for word; the other 55 came from alternate working transcripts and require comparison with the recordings before any public edits. Four older Spotify copies ended early to fit the producer’s former cap. Both new packages use the source recording and complete transcript. |
| Social accounts | The latest ledger checkpoints include Facebook 260, regular YouTube 246, X 239, primary Instagram 235, personal Instagram 210, Bluesky 246, Threads 158 and Truth Social 171. The social app’s normal next-post plan returned zero eligible memos. New playback checks cover the Facebook 260 reel and YouTube Short 26. |
| Apple Podcasts | The last recorded Connect check at 11:04 p.m. Eastern on December 10 requested sign-in. No Apple episode receipt is on file. Apple documents hosted HLS delivery or a video RSS feed for video shows. The direct Connect episode-creation guide covers subscriber audio. [Apple video delivery](https://podcasters.apple.com/support/5593-how-to-publish-video) · [Direct episode creation](https://podcasters.apple.com/support/825-how-to-create-an-episode) |

Both newly prepared jobs are private. The assigned publishers must check native drafts and scheduled items before submitting them. [Short 28](</Users/edgardelacruz/tmp/vm-posts/resume-20261211/short28/outputs/0028/YouTube Short.mp4>) · [Spotify video 259](</Users/edgardelacruz/tmp/vm-posts/resume-20261211/spotify259/VM259 - Spotify full video.mp4>) · [December 11 receipt evidence](</Users/edgardelacruz/tmp/vm-posts/resume-20261211/podcast-public-receipts.json>)

The existing YouTube video for memo 159 played through on both tracks. Its audio includes the end of the original recording followed by 2.34 seconds of padding. The podcast action for that video is playlist membership, subject to the existing review and publishing rules. [Playback and recording comparison](</Users/edgardelacruz/tmp/vm-posts/resume-20261211/playback-20261211/159-tail-source-match.json>)

## December 11 GbotV1 release receipts

As of December 11, 2026 at 08:52 AM ET, GbotV1 has completed the three actions Edgar assigned to this chat.

- [YouTube Short 28, Accidental Standing Desk](https://www.youtube.com/shorts/Y7hsh3l8FZE) is public. Both published tracks decoded to the end, and the dated description matches the complete staged transcript.
- [Spotify video 259, Home 35](https://open.spotify.com/episode/0QU0GnllSISQCv52iqdRks) is playable on Edgar’s Life. Spotify reports video and 56.32 seconds. The public episode description matches the full reviewed French transcript and recording date after correcting spaces at wrapped lines.
- [Memo 159 in the YouTube podcast](https://www.youtube.com/watch?v=zE0nT7RneR8&list=PLRFPerr2wmFQ) uses the existing video. The public playlist grew from 156 to 157 entries. An exact ID check covered both pages.
- The live social dispatcher offered zero Voice Memos on all eight ordinary accounts. Its Rhizome-first setting applies to several routes. Primary Instagram is exempt, but its worklist is exhausted and its next three recordings, 236–238, have outstanding transcript or visual checks. The protocol also reports missing routes for Apple Podcasts, personal Instagram and Threads. [Dispatch and route checks](</Users/edgardelacruz/tmp/vm-posts/resume-20261211/ordinary-social-routes.json>) · [Primary Instagram review](</Users/edgardelacruz/tmp/vm-posts/resume-20261211/Primary Instagram chronological review.json>)
- Spotify 260 has a privately staged video and complete dated caption. The app’s live publishing eligibility remains outstanding. [Render verification](</Users/edgardelacruz/tmp/vm-posts/resume-20261211/spotify260/Spotify render verification.json>)
- Next in the prepared Shorts queue are [32](</Users/edgardelacruz/tmp/vm-posts/gbotv1-podcast-20261210/short32>), [35](</Users/edgardelacruz/tmp/vm-posts/gbotv1-podcast-20261210/short35>) and [37](</Users/edgardelacruz/tmp/vm-posts/gbotv1-podcast-20261210/short37>). Each private job has a distinct reviewed photo, a checked video and its dated transcript. Memo 36 awaits spoken-word review.

## December 11 Voice Memos critical path

Master task MTL-0032 is first and in progress. GbotV1 verified the dated public transcript for each requested release.

| Destination | Verified release |
| --- | --- |
| YouTube Shorts | [32](https://www.youtube.com/shorts/yi_VYYNsJek), [35](https://www.youtube.com/shorts/wt7N-6jHn8M), [37](https://www.youtube.com/shorts/jyIS5VEXp_0). Each published video played through the closing audio. |
| Spotify | [260 on Edgar’s Life](https://open.spotify.com/episode/3xTLrt2tWS9ATqOAcOPii0). The public player reports 130.303 seconds and video. The 60-second public audio and video previews match the original recording. The listener page carries all 172 transcript words and the recording date. |
| Instagram | [259 on @pure_atheologist](https://www.instagram.com/p/Dg0L19IswgC/). The full dated French caption is 476 characters. |
| X | [259 on @pornotheologist](https://x.com/pornotheologist/status/2131429934258082238). The account accepted all 476 characters. |
| YouTube podcast | Existing videos 173, 177, 181 and 191 joined the [Edgar’s Life playlist](https://www.youtube.com/playlist?list=PLRFPerr2wmFQ), bringing it to 161 entries. Memo 159 was already present. |
| Apple audio RSS | Memos 159, 259 and 260 bring the [public audio feed](https://de0la0cruz.github.io/edgars-life-feed/feed-apple-audio.xml) to 157 items. Each complete audio file and dated transcript was verified. The Apple Podcasts directory submission still awaits sign-in. |

The app keeps separate account gaps. Facebook requires Advanced Protection, the personal Instagram account needs its own sign-in, Threads displayed an account moderation notice, and Bluesky has Edgar’s stop. Mini confirmed the signed-in Truth Social account @daidalos and its last individual memo at 171.
