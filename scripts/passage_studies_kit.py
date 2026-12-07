#!/usr/bin/env python3
"""Build the Passage Studies 69 posting kit from the iCloud series folder (read-only there).

Writes series/passage-studies-69/episodes.json (per episode: title, transcript = ElevenLabs
narration script, captions cut to each platform's limit) and queue.json (69 episodes x 9
destinations, status per placement). Captions follow Edgar's rule: the transcript is the caption,
cut at a word boundary where a platform's limit requires it. Account sign-ins are never recorded.
Usage: python3 -I scripts/passage_studies_kit.py [series_dir]
"""
import json, os, re, sys, hashlib

SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser(
    "~/Library/Mobile Documents/com~apple~CloudDocs/Passage Studies 69")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "series", "passage-studies-69")

DESTS = [  # id, label, kind, caption field
    ("youtube_podcast", "YouTube Podcast (playlist: Passage Studies)", "podcast", "long"),
    ("apple_podcasts", "Apple Podcasts (independent show: Passage Studies)", "podcast", "long"),
    ("spotify", "Spotify for Creators (show: Passage Studies)", "podcast", "long"),
    ("x_pornotheologist", "X @pornotheologist", "social", "long"),  # verified account: long posts (2026-12-07)
    ("facebook_antigod_notgod", "Facebook AntiGod NotGod", "social", "long"),
    ("instagram_edgar.dela.cruz", "Instagram @edgar.dela.cruz", "social", "long"),
    ("instagram_pure_atheologist", "Instagram @pure_atheologist", "social", "long"),
    ("bluesky_edgarinthemoment", "Bluesky edgarinthemoment.bsky.social", "social", "bluesky"),
    ("youtube_shorts_daidalos_zeus", "YouTube Shorts @Daidalos_Zeus", "social", "long"),
]
LIMITS = {"x": 280, "bluesky": 300, "long": 2200, "youtube_title": 100, "podcast_description": 4000}


def x_len(s):  # X weighted length: these code point ranges count 1, everything else 2
    w = 0
    for ch in s:
        c = ord(ch)
        w += 1 if (c <= 4351 or 8192 <= c <= 8205 or 8208 <= c <= 8223 or 8242 <= c <= 8247) else 2
    return w


def fit(header, body, tail, limit, measure=len):
    """header + body (+ tail if it fits); body cut at a word boundary with '…' when needed."""
    full = f"{header}\n\n{body}"
    if measure(full + tail) <= limit:
        return full + tail
    if measure(full) <= limit:
        return full
    words = body.split()
    while words and measure(f"{header}\n\n{' '.join(words)}…") > limit:
        words.pop()
    return f"{header}\n\n{' '.join(words)}…"


def transcript(srt_path):
    lines = []
    for block in open(srt_path, encoding="utf-8").read().strip().split("\n\n"):
        rows = block.splitlines()
        text = " ".join(r.strip() for r in rows[2:] if r.strip())
        if text:
            lines.append(text)
    return lines


release = json.load(open(os.path.join(SRC, "RELEASE_INDEX.json"), encoding="utf-8"))
published, published_v2 = {}, {}
PLATFORM_KEY = {"Facebook": "facebook_antigod_notgod", "X": "x_pornotheologist", "Bluesky": "bluesky_edgarinthemoment",
                "YouTube Shorts": "youtube_shorts_daidalos_zeus", "YouTube Podcast": "youtube_podcast",
                "Spotify": "spotify", "Apple Podcasts": "apple_podcasts"}
for l in open(os.path.join(SRC, "PUBLICATION.jsonl"), encoding="utf-8"):
    if l.strip():
        r = json.loads(l)
        if r.get("type") == "published_verified":
            key = ("instagram_" + r.get("account", "")) if r["platform"] == "Instagram" else PLATFORM_KEY.get(r["platform"])
            if key:  # v2 = the narrated film (2026-12-07 on); older rows are the music-only v1
                (published_v2 if r.get("film") == "v2" else published)[(int(r["episode"]), key)] = r["url"]

# Narration language and voice per episode (translations.json: lang=[en,fr,it][(n-1)%3], voice=[female,male][(n-1)%2])
TR_PATH = os.path.join(OUT, "translations.json")
TR = {t["n"]: t for t in json.load(open(TR_PATH, encoding="utf-8"))["episodes"]} if os.path.exists(TR_PATH) else {}
DISCLOSE = {"en": "Original AI-assisted visual essay. Narration: AI voice ({p}).",
            "fr": "Essai visuel original réalisé avec l’aide de l’IA. Voix : IA ({p}).",
            "it": "Saggio visivo originale realizzato con l’aiuto dell’IA. Voce: IA ({p})."}
# Narration provider per episode (2026-12-06): 001 was voiced with ElevenLabs; Edgar then switched the rest
# to ChatGPT Read Aloud (ElevenLabs downloads were blocked in Chrome and no API key was set).
NARRATION = {1: ("ElevenLabs", "Yuria")}
CHATGPT_VOICES = {("fr", "male"): "Rivage", ("fr", "female"): "Aube",
                  ("en", "female"): "Juniper", ("en", "male"): "Breeze",
                  # ChatGPT has no Italian voice; the Spanish (Argentina) pair reads the Italian text
                  ("it", "female"): "Tonada", ("it", "male"): "Faro"}


def narration(n, lang, gender):
    if n in NARRATION:
        return NARRATION[n]
    return ("ChatGPT", CHATGPT_VOICES.get((lang, gender)))

episodes, queue = [], []
for e in sorted(release, key=lambda r: r["n"]):
    n = e["n"]
    tr = TR.get(n, {})
    lang, voice = tr.get("lang", "en"), tr.get("voice", "")
    title = tr.get("title", e["title"])
    tags = e["full_caption"].strip().splitlines()[-1] if "#" in e["full_caption"] else "#PassageStudies"
    panels = tr.get("panels") or transcript(os.path.join(SRC, "subtitles", f"{n:03d}.srt"))
    body = "\n\n".join(panels)
    header = f"Passage Studies {n:03d}/069 · {title}"
    provider, voice_name = narration(n, lang, voice)
    tail_long = (f"\n\n{tr.get('reading_label', 'Reading')}: {tr.get('source', e['source'])}\n"
                 f"{DISCLOSE[lang].format(p=provider)}\n{tags}")
    caps = {
        "long": fit(header, body, tail_long, LIMITS["long"]),
        "x": fit(header, " ".join(panels), "\n\n#PassageStudies", LIMITS["x"], x_len),
        "bluesky": fit(header, " ".join(panels), "\n\n#PassageStudies", LIMITS["bluesky"]),
    }
    yt_title = f"{title} · Passage Studies {n:03d}"
    episodes.append({
        "n": n, "lang": lang, "voice": voice, "narration_provider": provider, "narration_voice": voice_name, "title": title, "title_en": e["title"], "author": e["author"], "source": tr.get("source", e["source"]),
        "film_v1": f"films/{n:03d}.mp4", "narration_script": " ".join(panels),
        "narration_sha256": hashlib.sha256(" ".join(panels).encode()).hexdigest(),
        "youtube_title": yt_title[:LIMITS["youtube_title"]],
        "captions": caps,
        "caption_lengths": {"long": len(caps["long"]), "x_weighted": x_len(caps["x"]), "bluesky": len(caps["bluesky"])},
        "caption_trimmed": {k: v.endswith("…") for k, v in caps.items()},
    })
    film_v2 = os.path.exists(os.path.join(SRC, "films-v2", f"{n:03d}.mp4"))
    episodes[-1]["film_v2"] = f"films-v2/{n:03d}.mp4" if film_v2 else None
    for did, label, kind, field in DESTS:
        url_v2, url = published_v2.get((n, did)), published.get((n, did))
        status = ("posted" if url_v2 else "posted_v1_music_only" if url
                  else "ready" if film_v2 else "needs_render_v2")
        queue.append({
            "n": n, "dest": did, "caption": field, "status": status, "url": url_v2 or url,
            "note": "" if url_v2 else ("posted before the narrated v2; do not repost" if url else ""),
        })

os.makedirs(OUT, exist_ok=True)
json.dump({"schema": "voice-memo-bot.passage-studies-69.episodes/v1", "source_dir": "iCloud Drive/Passage Studies 69",
           "limits": LIMITS, "destinations": [{"id": d, "label": l, "kind": k, "caption": f} for d, l, k, f in DESTS],
           "episodes": episodes}, open(os.path.join(OUT, "episodes.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
json.dump({"schema": "voice-memo-bot.passage-studies-69.queue/v1", "order": "001 -> 069",
           "status_values": ["needs_render_v2", "ready", "reconcile_before_post", "posted", "posted_v1_music_only", "blocked"],
           "placements": queue}, open(os.path.join(OUT, "queue.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
trim = {k: sum(ep["caption_trimmed"][k] for ep in episodes) for k in ("long", "x", "bluesky")}
print(f"episodes {len(episodes)} | placements {len(queue)} | already posted {len(published)} | trimmed captions {trim}")
