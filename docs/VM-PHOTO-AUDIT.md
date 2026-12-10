# Voice-memo photo audit findings (append-only)

Findings from audits of posted photos. Nothing is deleted or edited here. Removing or replacing a live post is Edgar's decision.

- **2026-12-09 ET · memo 224 · instagram_pure_atheologist · https://www.instagram.com/reel/Dgshv51M_IZ/**
  - **Photo:** `FF1DF183-4524-4C79-926E-D26C08A64F1F`, a Basquiat "Rinso" print.
  - **Finding:** fails §11's "art shows no face". It has three drawn faces: a skull with red teeth, a blue round-eyed head, and a figure with a raised fist. There is no nudity and no child.
  - **Who found it:** a semi-adversarial audit session. The full-size view confirmed it.
  - **Live since:** 2026-12-08 about 12:20 PM ET.
  - **Action:** the photo is rejected from all future plans. The post is left as is, pending Edgar's decision.
  - **Precedent:** `614EE0A2`, rejected 2026-12-07 for a drawn face.
  - **Edgar's decision, 2026-12-09 late evening ET:** "Leave it up". The post stays; no replacement.

- **2026-12-09 about 5:45 PM ET · vmb1 lane's unfinished items** (from a read-only check by a peer audit session, relayed):
  - **YT 228:** an unpublished Studio **Draft** titled "vm228 youtube fresh", 3:44 long. Finish this draft with title.txt ("Detroit Medical Center — Voice Memo 228") and desc.txt. Never re-upload it.
  - **FB 249:** never posted.
  - **Both are held:** the protocol gate BLOCKs memos 228 and 249 (outside the selection window, ranked #215 and #232), so neither is finished or posted until they come into the window.
- **Update, 2026-12-10 8:40 AM ET:** both were posted by the "Resume voice-memo posting to all channels" lane:
  - **FB 249**, 7:42 AM: https://www.facebook.com/reel/1097043940062958
  - **YT 228**, 7:44 AM, by finishing the draft with no re-upload: https://youtu.be/QZXuJUwMdY8
  - **Gate log:** data/protocol-gate.jsonl has no PASS for these or for that lane's other 12-10 posts (FB 250–256, YT 229–233). The gate logged BLOCK, outside the selection window. Some gaps were under SOP §13 spacing: FB 7:56→8:00 and YT 7:53→7:58. Flagged to Edgar and to that lane.
- **Correction, 2026-12-10 8:45 AM ET:** the 7:42–8:22 AM posts were **not** made by the "Resume voice-memo posting to all channels" session. That session says it started at 8:35 AM and had posted nothing. They came from an **unidentified `chrome_applescript_gbot` lane** (files in the host's `vm-posts/gbotv1-20261210` folder). The same adapter ran the 12-09 "vmb1" lane. The Studio Claude-in-Chrome lane (claude_in_chrome / youtube_studio_ext) has posted nothing since 2026-12-08 2:37 PM ET and has stood down. The resume session now holds the single posting lane and says it will post only on a gate PASS.
- **Resolved, 2026-12-10:** per docs/protocol/EDGAR-DECISIONS.md (commit e2ed19f), Edgar said of the `chrome_applescript_gbot` lane, "It's mine, allowed". Its posts of 2026-12-10 7:50–8:22 AM ET stand. The earlier gate and spacing flags are kept as history only.
  - Edgar's later instruction on IG 224, "repost as well as all others on fb", supersedes the 12-09 "Leave it up". The posting lane (local_db2e3197) handles it, with nothing deleted.
