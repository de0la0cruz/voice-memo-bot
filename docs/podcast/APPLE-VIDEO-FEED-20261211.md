# Apple-only video RSS feed for Edgar's Life (built 2026-12-11, GbotV1)

- **Edgar's decision (Dec 11, 9:53 AM ET, relayed by GbotAR0):** "Apple Podcasts video: build an Apple-only video RSS feed for Edgar's Life that leaves out memo 1. Edgar signs in to Podcasts Connect and submits it himself." At 9:55 AM ET he added: "Finish the Apple-only video feed now (memo 1 left out). From here on, every voice memo goes into it as video."
- **File:** `edgars-life-feed` repo, `site/feed-apple-video.xml`, commit `63d385f` (pushed to origin/main at 9:54 AM ET). New file only; `feed-video.xml` and `feed.xml` are byte-identical to before (sha1 69b19c25… and 25ef7abb…).
- **Public URL:** https://de0la0cruz.github.io/edgars-life-feed/feed-apple-video.xml (HTTP 200 application/xml at 9:57 AM ET; the served bytes match the committed file).
- **Episodes:** 154, the same as `feed-video.xml` (155) minus memo 1, in the same order.
- **GUIDs:** `edgars-life-apple-video-vmNNN`. All are unique, and none overlaps the `edgars-life-video-vmNNN` GUIDs in feed-video.xml.
- **Channel:** same title, author, owner, category (Society & Culture › Personal Journals), artwork (cover.jpg, 1400×1400), itunes:type episodic and itunes:explicit true as feed-video.xml. The atom:link self points to the new file.
- **Validation:** `xmllint --noout` OK, and the Python ElementTree parse OK. Every item field except the GUID is identical to its source item. All 154 enclosures are type video/mp4, and their lengths match the v1-batch1 release assets (0 mismatches).
- **Enclosure spot-check:** memos 254, 079 and 002 each return HTTP 302 to GitHub release storage, then HTTP 200. The byte counts match the feed lengths. The files are H.264/AAC MP4. GitHub serves them as `application/octet-stream`, not `video/*`; the RSS enclosure declares `video/mp4`.
- **Not done:** nothing was submitted to Apple, and Apple sign-in was not touched. Adding later memos to this feed (the 9:55 AM "every voice memo goes into it as video") has not started.
