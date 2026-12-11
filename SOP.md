# Voice Memo Bot — standing SOP (all rules to date)

Compiled 2026-12-03 from AGNG Posting `docs/SOP_CURRENT.md` (rules t3072u, t3116u, t3139u, t3475u–t3489u, t3550u, t3560u–t3578u), `docs/SCHEDULE_RULES.md`, `PARALLEL_FEED_FROM_109.md`, `PHOTO_POOL.md`, and Edgar's GAR-72 call. Reference copies are in `docs/engine-sop/`.

## 0. Modes
- **Write-forward only.** Never delete, overwrite or rewrite history. New facts are appended (new ledger rows, new commits). No force-push.
- **Maximum rigor.** Never claim POSTED, GREEN or LIVE without a verified permalink and an observed playback check. Every mirror is SHA-256 verified.
- Never touch `AG_NG_GITHUB_TOKEN`. Never type passwords, never extract cookies/session tokens, never write to iCloud from a posting lane.

## 1. Queue
- Strict catalog order (`data/ARCHIVE_CATALOG.csv` positions). No random picks.
- **Resume from the last posted memo only**: the next memo is the first catalog position after the last in-order posted memo (seed: 158 → **159**).
- **Never re-post** a memo on a platform that already has it (`data/posted-memos.json`, plus every engine ledger). `scripts/preflight.py` refuses it.
- Owner holds stay held until Edgar decides: **91** (caption/transcript problem), **99** (1.15 s silence), **119** (already live on 5 platforms), **16** owner-skipped (near-silent; live on Facebook only). Pre-post ID-scan holds are added automatically (SSN/ITIN/card patterns; the number is never logged).
- Unposted gaps below the frontier (**141**, **155**) need Edgar's call before they are posted out of order.

## 2. Platforms (8, in this order) and hosts
1. X @pornotheologist — Mini
2. Facebook page AntiGod NotGod (page only) — Studio/Mini
3. Instagram @pure_atheologist — **Studio**
4. Instagram @edgar.dela.cruz — **Mini**
5. Threads @pure_atheologist — Mini
6. Bluesky edgarinthemoment.bsky.social — Studio (API)
7. Truth Social @daidalos — Studio/Mini
8. YouTube @Daidalos_Zeus — Studio
Instagram runs in parallel: **Mini = @edgar.dela.cruz, Studio = @pure_atheologist**. One Chrome posting session per browser profile at a time.

## 3. Captions
- Verbatim, word-for-word transcript in Edgar's voice; never a summary; no hashtags added.
- Anonymize only Lionel, Samantha, Christine Stevens, Judge Tricia Dare (never mention Samantha publicly).
- **Instagram** and **Truth Social**: cut at a word boundary ending with "et cetera" when over the limit (IG 2,200). Truth Social: part 1 only, **no reply threads**.
- **Threads** and **Bluesky**: threaded with the minimal number of parts, full verbatim transcript (Threads ≤500 chars/part, Bluesky ≤300 chars/part numbered i/n, video on the first post).
- **Threads**: if the video is over 5:00, post a **text-only thread** (never skip, never truncate).
- X: one long post. Facebook: Reel if it accepts the full video, otherwise a regular page video; never truncate.
- YouTube: title from catalog (≤100 chars), description verbatim (≤5,000, "et cetera" cut). Never click Verify.

## 4. Visuals (memo 109 onward)
- Random photo **or** video from the Studio photo pool (`~/tmp/vm-posts/photo-pool/`, NudeNet-filtered, global no-reuse ledger, even spread).
- Video clips are **muted** and **looped to the full memo length**; Edgar's voice is the audio; the **verbatim text overlay** runs on screen. 1080p.
- No nudity of any kind: no nipples, no buttocks, no artistic nudes.
- Never show Lionel, Samantha, Christine Stevens, Judge Tricia Dare or Joy Dominick.
- Videos only (no text-only posts except the Threads >5:00 rule).

## 5. Pacing and stops
- Minimum spacing per platform (engine default 8 min).
- **Batch of 200 memos → 8-hour break** (engine also enforces 100 posts/platform → 8 h break). Batch 1 runs from 134 with cap 200; after batch 1 a six-day break.
- Every 10 memos: reconcile all platforms and catch up laggards before the next ten; no platform drifts >10 memos behind.
- **Rate limit / warning / block / verification prompt → stop that platform and archive its backlog**; when the limit lifts, catch up at **10 per day for 6 days**. Never force a rate-limited platform.
- Mini keeps the 5 GB free-disk floor; never stage large media on the Mini when it is below it.

## 6. Reporting
- One **8-platform rundown per memo**, only once the memo is live on every non-rate-limited platform: each platform with its link or the reason it is missing. Sequential memo order. No piecemeal updates, no second rundown for an already-reported memo.

## 7. Playable commands
- `AGNG app: post next` → next 1 memo in order.
- `post next N` → next N memos.
- `post <memo#>` → that memo only, after preflight (refuses held/posted).
- `post the 200 memos` → a 200-memo batch from the current start, then the 8-hour break.

## 8. Voice engine — ElevenLabs AI Creator (added 2026-12-03, write-forward)
- All **generated** video/podcast voiceover (AGNG/Spark text-to-video, narrated posts, podcast intros/outros, narrated episodes) uses **ElevenLabs AI** (Edgar's Creator subscription, via Chrome), **female or male, French or English as specified**. This replaces the older macOS Daniel TTS rule for generated audio; the earlier text stays in history.
- **Voice memos keep Edgar's original recorded voice** (including `109+`) unless Edgar explicitly asks to re-voice a specific memo. Captions stay verbatim.
- Details: `docs/SOP-ELEVENLABS-VOICE.md`; defaults in `data/voice-config.json` (`python3 scripts/vmb.py voice`).


## WRITE_FORWARD — ElevenLabs narration v1.0.0 (2026-12-03)

All new video/podcast narration follows [the versioned Chrome playbook](docs/NARRATION_POLICY.v1.md).
Use ElevenLabs through **Google Chrome**, natural synthetic AI female/male voices,
French or English as requested; **both female and male for each two-voice episode**.
Creator subscription is **user-reported** until the main agent checks the existing UI;
quota remains unknown until observed. Optional API disabled, no API engine claimed,
no unapproved/local voice substitution, purchases, or cloned-human claims.

Record actual provider, voice IDs/names, language, model/version/settings (explicit
unknowns allowed only where unavailable), script SHA-256, output audio SHA-256,
consent/AI disclosure, quota observation and generation evidence. A specification is
not generation. This supersedes earlier future-narration local/free TTS defaults;
other local planning tools retain their roles. Existing approved French Anna + Richie
Tekan cuts and all earlier approved assets remain valid, untouched and not rerendered.

Mini adoption here is **guidance/config only**, not verified engine enforcement or
four-host deployment. See `docs/narration-policy.v1.json` at this tree root. Main agent
retains browser/publication ownership. No publication ledger, receipt, account-status,
current pointer, running service, active media or queue is changed by this amendment.


## WRITE_FORWARD — Creator account evidence, 2026-12-04 ~00:55 UTC

Creator plan is now **VERIFIED_UI**, based on Edgar's direct observation reported
in this chat of the existing ElevenLabs Chrome `/app/home` profile menu:
**My Workspace; total 131,000 credits; remaining 121,721 credits**. This supersedes
the earlier user-reported plan status above. [Dated evidence](docs/narration-account-observation.20261204T0055Z.json) records
the attribution; this sidecar did not inspect or control the browser. No email,
OAuth URL/token or credential is retained. The credit count is a snapshot only:
**refresh the balance before every future generation**, never reuse it as a live
entitlement. No generation, credit use, upgrade, API call or voice cloning occurred
in the reported sign-in. Existing approved cuts, Chrome ownership and all production
guards remain unchanged. Blank per-production specifications still require a fresh
observation and actual generated audio; this evidence does not complete them.


## 9. Cloudflare rhizome control room — modus operandi (added 2026-12-03, write-forward)

Edgar's new modus operandi for the Cloudflare rhizome control room (group chat, 2026-12-03), recorded here lane-scoped to Voice Memo Bot. Full text: `docs/MODUS-OPERANDI.md`. This lane does **not** deploy Workers, purchase domains, or set Cloudflare secrets; hub/deploy is owned by GbotAR0.

- Stack: Cloudflare Workers Free + SQLite Durable Objects + Agents SDK, living inside `Edgar's AI Applications/` on every host (no second parallel tree).
- Durable Object topology mirrors the rhizome: `HostStatusAgent` (studio / mini / air / box); `AppRegistryAgent` main + group facets (`group/01-core-hubs`, `group/gbotar0-apps`, `group/chaucer-apps`, `group/02-independent-bot-apps`, `group/03-extraneous`). This repo belongs to **`group/02-independent-bot-apps`**.
- `/topology` (or `/rhizome`) is a live graph route: pure projection of the existing WebSocket stream, no new storage.
- Registry (`build-registry.py` walking real folders on Studio → `src/registry.json`) is the single source of truth. The public registry carries name/slug/pointer metadata only — never paths, content, or secrets. AGNG2 stays pointer-only. This lane publishes `registry-entry.json` for the hub to ingest.
- Heartbeats every 5 minutes. Hosts keep a local `state/LAST_EDGE.json` last-successful-heartbeat stamp to resume after sleep or network drop without double-claiming jobs (launchd on Macs; systemd unit on the box — template only here; this lane does not install the service). See `state/LAST_EDGE.json.example` and `docs/vmb-heartbeat.service.example`.
- Domain hygiene: one public domain only (prefer `edgaraiapps.com`), one project folder. Writes stay behind `x-edgar-key`; public read-only for v1; Cloudflare Access later in front of `/` and `/topology`; `/api/registry` and `/health` may stay public.
- Inline HTML + WebSocket in the Worker is acceptable for v1; the static shell may later move to Cloudflare Pages without touching the Durable Object layer.
- Do not claim GREEN or LIVE. LIVE is only when the domain purchase is confirmed and all four host heartbeats report; this lane never invents that state.
- Edgar's "100 agents / 1000 sub-agents" ask is honored here as SOP-Parallelism across disjoint repos/hosts within the 4–6 concurrent workstream cap, not as literal fan-out on this repo.

Lane tasks: `MASTER-TASK-LIST.md` (VMB-CF-01…04). Public-safe registry record: `registry-entry.json`.

## 10. YouTube visibility — PUBLIC, always (Edgar 2026-12-05 ~1:15 PM ET, write-forward)

Edgar, 2026-12-05: "Why are the YouTubes being submitted as private? They should be public. Please reset all videos that you have posted as private as public, and all future videos."

- Every voice-memo upload to YouTube @Daidalos_Zeus is **Public** — at upload time, every time. Never Private, never Unlisted, never "Saved as private" as a resting state. (This was already the rule in `docs/engine-sop/sop/6-YouTube.md` and `docs/SOP-YOUTUBE-MANUAL-UPLOAD.md` step 8; it is restated here so no lane copies the old Private precedent.)
- Root cause of the Private uploads: the Claude Code lane (2026-12-05, memos 159–164) matched the 155 earlier channel uploads, which were Private (most likely forced Private by YouTube for an unverified API upload app), instead of following this SOP. That was wrong; the SOP wins over precedent.
- Correction: memos 159–164 and the 155 earlier voice-memo uploads (memos 1–158 except 16/91/99/119/141/155, plus 195/252/254) are switched to Public in YouTube Studio by bulk edit, matched by video id only. None of them is on a hold (holds: 16, 91, 99, 119, 141, 155, and the SOP §4 hold list 166–258). Each change gets a `visibility_change` row in `data/vm-posting-audit.jsonl`.
- Not switched: the superseded duplicate Short of memo 160 (`iPFrPcluyJ8`, replaced by the regular upload `V4gKswgS0t0`) stays Private so the memo is not public twice; and any private video that is not a voice memo (e.g. the French "voix masculine" series) is left untouched.
- Held memos stay unpublished on YouTube as on every platform. Never click Verify.
- Correction (3:47 PM ET): the 155 earlier Private uploads came in through the podcast **RSS feed import**, which set them Private (not an API upload). After the manual switch YouTube stops syncing that field from the RSS feed. All 161 are Public; verified 0 voice memos left Private.

## 11. A fresh photo for every post — never a repeat (Edgar 2026-12-06 ~9:45 AM ET, write-forward)

Edgar, 2026-12-06: "i have seen reused images there is a 15k photos library in my iphtos to chosose from chose as thematic an image : art people places things and then post it -- keep list on tree and ledges ... keep list and vary fotos moving forward i should never see another repeat again".

- **One photo, one post.** Every post on every platform gets its own photo. Two platforms never share a photo for the same memo, and no photo ever comes back for a later memo. This replaces "the same memo pack on every platform" from §4: the pack now gives only the audio (copied, unchanged); the picture is new each time.
- **Thematic: art, people, places, things.** For each memo the largest local Ollama model reads the memo's own text and names one scene per theme and the theme that fits best. CLIP (ViT-B-32) matches each scene to the best unused photo in that theme. The four platforms of a memo get the four themes in turn, best theme first.
  - *people* = Edgar alone (every tagged face is Edgar, and on-device Vision finds at most one face).
  - *art / places / things* = no face at all.
- **Never a repeat.**
  - A photo is eligible only if its id appears in no earlier pack, pack log, post, audit row, ledger or plan.
  - Its picture must also not be a near-twin (CLIP cosine 0.90 or more) of any frame of any earlier video, or of any photo already used. This catches edited copies and re-imports of the same picture.
- **Hard exclusions stay.** These are all kept:
  - the photo pool's screening (NudeNet, CLIP nude-art, hidden, screenshots, Lionel and any other-person tags);
  - no children at all;
  - no documents, receipts, screenshots, blurry, dark or messy shots;
  - §4's never-show list.
- **Eyeball first.** Every planned photo is looked at on a contact sheet before its video is made. A photo that fails is rejected into the rejected list and the slot is refilled.
- **The list.**
  - Each photo is appended to the pool's used ledger and the per-post photo ledger when its video is rendered.
  - Its id and theme go into the post's audit row (`photo_uuid`, `photo_theme`, `photo_note`) when the post is recorded.
  - `data/vm-photo-ledger.jsonl` / `docs/VM-PHOTO-LEDGER.md` in this repo list every fresh photo with its memo, platform, theme and post link. They hold ids and themes only: no file paths, no places, no faces.
  - Every change is committed, pushed and given a Cosmos entry like every other post.
- **The video.** Square 1080×1080 for X, Facebook and Instagram (the frame every earlier pack used); 16:9 1920×1080 for YouTube, so it is always a regular video and never a Short. The photo is fitted whole over a blurred fill of itself. The memo's audio is copied unchanged.
- The YouTube 174 upload that reused a picture stays a Draft (never published). Edgar may delete it himself; posts and drafts are never deleted by an agent.

## 12. WRITE_FORWARD M.O. — all-platform voice memos, both YouTube formats, iCloud Photos (Edgar 2026-12-07 7:59 AM ET)

Edgar, in chat: "For YouTube, we're doing both YouTube podcasts and YouTube Reels. So do both. ... this is voice memos ... if it's the same, lift that hold and do it. ... you're using every picture in my photos. It's 15,000 pictures plus on my iCloud photos. Access it. ... I meant Apple Podcasts direct as MP3 because only Apple Podcasts is going to be audio. The rest are going to be video".

- **Platforms (video):** X @pornotheologist, Facebook AntiGod NotGod, Instagram @pure_atheologist, Instagram @edgar.dela.cruz, Bluesky edgarinthemoment, YouTube @Daidalos_Zeus, Spotify podcast, YouTube podcast. **Audio only:** Apple Podcasts, direct upload (MP3), no RSS.
- **YouTube: both formats.** Every memo goes to YouTube as (a) the regular 16:9 video in the podcast/playlist and (b) a vertical YouTube Short ("Reel"). This supersedes §11's "never a Short" for YouTube; the two uploads are one memo in two formats, not a duplicate repost. Public, never Verify.
- **Edgar's Life = the voice-memo podcast** (backlog: "Edgar's Life (voice-memo podcast)"). Its HOLD is lifted; go recorded in .
- **Photo source = Edgar's whole iCloud Photos library (15,000+).** A photo not yet downloaded still counts: fetch the original (Photos app download or icloud.com/photos in Chrome) and use it. §11 still applies in full: one never-used photo per post, thematic, eyeballed first, and every hard exclusion (nudity, children, never-show people, documents/screenshots).
- (Correction, write-forward: the go above is recorded in `data/podcast-upload-status.json`; the path was dropped from the line above by a shell quoting slip.)

- (2026-12-07 8:46 AM ET, write-forward) **Cross-Mac photo ids differ.** The Studio's `photo_uuid` values are not found in the Mini's Photos (6 of 6 tested, 104,381 items) or the Air's (6 of 6, 111,137 items). An id-only check on another Mac cannot see Studio-used photos. Fresh-photo media is built only where the used set can be matched (the Studio, or any Mac with a cloud-GUID or CLIP content match against the Studio's used set and pre-12-06 packs).
- Planned cross-Mac key (proposed by the Air session): once the Studio is online, one read-only query on the Studio's Photos.sqlite maps each used ZUUID to its ZCLOUDASSETGUID, covering every audit row with `photo_uuid` plus the photo-pool and pack logs. The map is committed as ids only. Other Macs then check repeats by cloud GUID; a CLIP content match still covers non-iCloud and edited copies.

## 13. Widened photo supply for rounds 30–50, with the checks that came with it (Edgar 2026-12-07, write-forward)

Edgar, in chat, 2026-12-07: "Yes widen so 30-50 can post".

Rounds 21–50 post four platforms per round (X, Facebook, Instagram @pure_atheologist, YouTube), so they need 120 never-used photos. The §11 pool ran short at round 29, so Edgar approved widening it. §11 still applies in full. What changed:

- **Three ways in, all still one photo per post:**
  1. **Near-miss photos.** A photo that only just failed one CLIP screen is shown on a near-miss contact sheet. It is admitted only after it has been looked at, and only with a reason, in the append-only approved list. 30 were admitted on 2026-12-07.
  2. **Figure artworks.** 1,186 artworks had been held back only as "unsure figure". They are admitted if all of these hold:
     - CLIP nude-art scores below 0.20;
     - NudeNet finds nothing;
     - the artwork is not in the people category.
     Each one is marked in the plan as `widen2`.
  3. **Smaller photos.** The shortest side may now be 720 px (it was 900 px). These scale up slightly in the 1080 frame.
- **What did not change:**
  - the never-repeat rule;
  - the near-twin screen: CLIP 0.90 against every earlier frame and every used photo, and 0.85 between photos in the same plan;
  - the text, child, nude, machine and shirtless screens;
  - §4's never-show list.
- **Look at it full size.** Any planned picture that shows a figure (painting, print, sculpture, figurine, people in a scene) is looked at full size before its video is made, not only as a contact-sheet thumbnail. This applies to every widened photo.
- **No nudity and no children, even in art.** This covers schematic or stylized nudes, nude figurines, and child figures in prints or paintings. If in doubt, reject and refill. On 2026-12-07 two widened artworks were caught at full size and put in the rejected list:
  - a painting with schematic nude figures;
  - a print with a child figure.
- **YouTube descriptions keep their date.** When a description runs over 5,000 characters, only the body is cut, ending in "et cetera". The closing "Voice memo, <date>." line is never cut. This was found on memo 200 (fixed before upload): cutting the whole text had dropped the date, and a post without its date fails the check below.
- **Sharing the accounts with other lanes.** Other lanes post to the same Facebook and Instagram accounts.
  - Space posts at least 8 minutes apart on X, Facebook and Instagram, and at least 10 minutes on YouTube. Count from the last recorded post.
  - Make no X, Facebook or Instagram post at :03–:08 or :28–:33 past the hour. These are the quiet windows agreed with the other lanes.
  - Find our post by its caption, never by its place in the grid.
- **Every post must PASS five checks, or it is not recorded:**
  1. **Duplicate check:** 0 earlier ledger rows for that memo and platform.
  2. **Fresh photo:** never used before, and looked at.
  3. **Playback:** checked on the live page (the video loads and plays, at the full length).
  4. **Full caption with its date:** the live text shows the caption's first words, its last words and "Voice memo, <date>.".
  5. **Recorded:** a ledger row, a git commit and push, and a Cosmos entry.
- **Still waiting on Edgar:**
  - Instagram @edgar.dela.cruz stays out until Edgar signs in. Agents never type passwords.
  - Bluesky stays off for this run.
  - The YouTube 174 draft stays unpublished.

## 14. Instagram's caption count, a third widening, and Facebook's copyright pre-check (2026-12-08, write-forward)

- **Instagram counts accented letters as two.** Instagram measures its 2,200 limit on the decomposed (NFD) text, so "é" counts as 2. On IG 218 a 2,198-character Spanish caption lost its "Voice memo, <date>." line. The fix was to edit the live caption to a cut body ending in "…" plus the date line, then verify it.
  - `ext_post.py prep` now measures the NFD length for Instagram. When it is over 2,200, it cuts only the body, at a word, and keeps the date line.
  - Before sharing, check that the composer counter reads ≤ 2,200 and that the text ends with the date line.
- **Third widening (`widen3`), within §13's approval.** When rounds 39–50 ran out of photos, the shortest side was lowered to 600 px for a small set. These photos are marked `src widen3` in the plan. Every other §11/§13 screen is unchanged, and each photo is looked at full size.
  - One candidate showed a real payment card inside a print and was rejected. Edgar decides whether it leaves the pool for good.
- **Look at the rendered frame, not the plan's scene label.** The plan's "scene" text is a CLIP guess and is often wrong. For example, "man in shadows" turned out to be a church door, and "Balinese mask" turned out to be a painted bird. Before posting, pull a frame from the prepared video and check it against §4 and §13. Record what the frame actually shows.
- **Facebook's "Checking for copyrighted content" can hang.** On 2026-12-08 it hung for more than 12 minutes on FB 236.
  - The stuck composer was discarded unposted, re-uploaded and checked again.
  - If the Post button is enabled, Public is set and Story is off, post outside the quiet windows. Facebook keeps checking after publishing.
  - Then confirm there is exactly one live reel for that memo, found by its caption.
- **Record time vs click time.** The ledger row is written after verification. Near a quiet window the row's time can fall inside the window even though the post click was outside it, so the report notes the click time.

## 15. WRITE_FORWARD — Apple video feed, YouTube podcast episodes, every social, Chrome History sign-in, app-driven posting (Edgar 2026-12-11, added ~10:00 AM ET by GbotAR0)

Source: Edgar, Dec 11, 2026: 7:11 AM ET ("post voice memos on ollama on studio largest model … all into all socials and all videos into podcasts"; "do it via app and updated the app with every action push and commit git"), 9:53 AM ET widget answers, and 9:56 AM ET (t4206u). Earlier sections are unchanged; where they conflict, this section is the newer rule.

- **Apple Podcasts = video through an Apple-only RSS feed, memo 1 left out, for every memo going forward.** This replaces the earlier "Apple direct upload only, no RSS" and "Apple audio only" rules. The feed is `edgars-life-feed/site/feed-apple-video.xml`, public at https://de0la0cruz.github.io/edgars-life-feed/feed-apple-video.xml (154 video episodes at build, memo 1 left out; see `docs/podcast/APPLE-VIDEO-FEED-20261211.md`). Every new voice memo is added to this feed as video. Edgar submits the feed to Apple Podcasts Connect himself; agents do not sign in to Apple.
- **YouTube podcast: the existing YouTube videos count as the podcast episodes.** Fill the podcast slot by adding the existing video to the Edgar's Life playlist (https://www.youtube.com/playlist?list=PLRFPerr2wmFQ). No second full-length copies.
- **Post to every social, not just Spotify and YouTube:** X @pornotheologist, Facebook AntiGod NotGod, Instagram @pure_atheologist, Instagram @edgar.dela.cruz, Threads @pure_atheologist, Bluesky (subject to its STOP file), Truth Social @daidalos, plus the podcast slots (Apple video feed, Spotify video, YouTube Short, YouTube podcast playlist). Fill only missing slots; never re-upload anything already posted. The posted-links inventory is `data/POSTED-LINKS-INVENTORY.md`.
- **Studio Chrome sign-in without the passkey prompt.** Never type a destination URL into the address bar, because that triggers a passkey prompt. Open a new tab, pick the site from Chrome History (for podcast creators, the "create a podcast" / Spotify for Creators or Podcasts Connect history entry), and sign in with the saved account from there. Agents never type passwords or use the passkey.
- **Posting runs through the voice-memo-bot app, driven by the Studio's largest Ollama model, `llama3.3:70b`.** The app is updated with every action, and every action gets a git commit and push (normal push; never force, amend, or `--no-verify`).
- **Queue rule (Edgar 9:55 AM ET, recorded by GbotV1 in `docs/protocol/posting_protocol.json` addenda):** run the queue through the app in catalog order, and skip and log any platform with no connection instead of blocking on it.
- **Holds kept (do not post):** 1, 6, 7, 9, 13, 14, 16, 20, 24, 27, 91, 99, 119, 141, 155, 166, 189, 231, 241, 243, 257, 258. Only Edgar releases a hold.
- **Bluesky STOP file stays.** Do not clear or move it; only Edgar lifts it.
- **Speed:** Edgar (9:56 AM ET) said posting is too slow. Overnight, after 1:17 AM ET, the ledger records only two posts (YouTube Short 28 at 8:35 AM and Spotify 259 at 8:41 AM). Report the posting rate from ledger timestamps, and name blockers rather than monitoring silently.


## 16. Independent Voice Memo routes, December 11, 2026

Voice Memos take priority in the ordinary posting app. Each signed-in account receives its reviewed missing recordings in catalog order. A stopped or disconnected account retains its gap while other accounts proceed. The Rhizome lane keeps ownership of its own work.

The Studio and Mini each run one ordinary posting app. Their Voice Memo jobs use a per-host Chrome lock shared with the native publisher, preserve existing warnings and account stops, and verify the account, photo, spoken content, dated caption and public receipt. The ordinary queue accepts a reviewed package only for its named account and assigned publisher. Direct a manual handoff to a single publisher before a post.
