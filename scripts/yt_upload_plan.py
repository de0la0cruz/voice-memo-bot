#!/usr/bin/env python3
"""Emit a manual YouTube Studio upload checklist for Edgar's Life episodes.

Reads the podcast video feed and posting receipts. Prints the next N
episodes that are not yet in the ledger under youtube. Never uploads, never
opens Chrome, never writes the ledger or any other file.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NS = {
    "itunes": "http://www.itunes.com/dtds/podcast-1.0.dtd",
    "atom": "http://www.w3.org/2005/Atom",
}
PLAYLIST_ID = "PLRFPerr2wmFQ"
PLAYLIST_URL = f"https://www.youtube.com/playlist?list={PLAYLIST_ID}"
CHANNEL = "@Daidalos_Zeus"
HOLDS = {91, 99, 119, 141, 155}
HOLD_WHY = {
    91: "owner hold",
    99: "owner hold",
    119: "owner hold (SSN); do not post further without Edgar",
    141: "hold until website and file copies are done",
    155: "hold until website and file copies are done",
}
DEFAULT_N = 10
FEED_CANDIDATES = [
    Path(os.path.expanduser("~/Desktop/edgars-life-feed/site/feed-video.xml")),
    Path(os.path.expanduser("~/Desktop/edgars-life-feed/site/feed.xml")),
]


def text_of(el, path, default=""):
    if el is None:
        return default
    found = el.find(path, NS)
    if found is None:
        found = el.find(path)
    if found is None or found.text is None:
        return default
    return found.text.strip()


def memo_from_item(item):
    guid = text_of(item, "guid")
    title = text_of(item, "title")
    itunes_title = text_of(item, "itunes:title")
    for blob in (guid, title, itunes_title):
        m = re.search(r"(?:vm|voice[ -]?memo[ -]?)(\d{1,4})", blob, re.I)
        if m:
            return int(m.group(1))
    return None


def local_video_path(n: int) -> str | None:
    padded = f"{n:03d}"
    candidates = [
        Path.home() / f"tmp/vm-posts/pack-more/batch/pos{padded}/vm{n}.mp4",
        Path.home() / f"tmp/vm-posts/pack-more/batch/pos{padded}/vm{padded}.mp4",
        Path.home() / f"tmp/vm-posts/batch/pos{padded}/vm{n}.mp4",
        Path.home() / f"Desktop/edgars-life-feed/build-notes/vstage/edgars-life-vm{padded}.mp4",
        Path.home() / f"Desktop/edgars-life-feed/site/video/edgars-life-vm{padded}.mp4",
    ]
    for p in candidates:
        if p.is_file():
            return str(p)
    return None


def resolve_feed(cli_feed: str | None) -> Path:
    if cli_feed:
        p = Path(os.path.expanduser(cli_feed))
        if not p.is_file():
            raise SystemExit(f"yt_upload_plan.py: feed not found: {p}")
        return p
    env = os.environ.get("EDGARS_LIFE_FEED")
    if env:
        p = Path(os.path.expanduser(env))
        if p.is_file():
            return p
    for p in FEED_CANDIDATES:
        if p.is_file():
            return p
    raise SystemExit(
        "yt_upload_plan.py: no feed found. Pass --feed PATH "
        "(tried ~/Desktop/edgars-life-feed/site/feed-video.xml and feed.xml)."
    )


def load_ledger():
    path = ROOT / "data" / "posted-memos.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    posted = {}
    skipped = {}
    for m in data.get("memos") or []:
        n = m.get("memo")
        if n is None:
            continue
        yt = (m.get("posted") or {}).get("youtube") or {}
        url = (yt.get("url") or "").strip()
        if url and "/shorts/" not in url:
            posted[int(n)] = url
        note = (m.get("not_posted") or {}).get("youtube") or {}
        if note:
            skipped[int(n)] = note
    audit = ROOT / "data" / "vm-posting-audit.jsonl"
    if audit.is_file():
        with audit.open(encoding="utf-8") as receipts:
            for line in receipts:
                if not line.strip():
                    continue
                row = json.loads(line)
                url = row.get("url") or ""
                if (row.get("event") == "posted" and row.get("memo") is not None
                        and row.get("platform") in {"youtube", "youtube_podcast", "podcast_youtube"}
                        and url and "/shorts/" not in url):
                    posted[int(row["memo"])] = url
    return data, posted, skipped


def youtube_description(text):
    if len(text) <= 5000:
        return text
    date = re.search(r"(?:^|\s)(Voice memo, [A-Za-z]+ \d{1,2}, \d{4}\.)\s*$", text)
    footer = "\n\n" + date.group(1) if date else ""
    body = text[:date.start()].rstrip() if date else text
    ending = " et cetera"
    available = 5000 - len(ending) - len(footer)
    prefix = re.match(r"(?s).{0,%d}(?=\s|$)" % available, body)
    if not prefix or not prefix.group().strip():
        return "et cetera" + footer
    return prefix.group().rstrip() + ending + footer


def parse_items(feed_path: Path):
    tree = ET.parse(feed_path)
    root = tree.getroot()
    channel = root.find("channel")
    if channel is None:
        raise SystemExit(f"yt_upload_plan.py: no <channel> in {feed_path}")
    rows = []
    for item in channel.findall("item"):
        n = memo_from_item(item)
        if n is None:
            continue
        enc = item.find("enclosure")
        enclosure = enc.get("url") if enc is not None else ""
        title = text_of(item, "title") or text_of(item, "itunes:title")
        desc = youtube_description(text_of(item, "description") or text_of(item, "itunes:summary"))
        rows.append(
            {
                "memo": n,
                "item": f"vm{n:03d}",
                "title": title,
                "description": desc,
                "enclosure_url": enclosure,
                "file_path": local_video_path(n),
                "playlist_id": PLAYLIST_ID,
                "playlist_url": PLAYLIST_URL,
                "channel": CHANNEL,
            }
        )
    # catalog order (memo number), not the feed's newest-first order
    rows.sort(key=lambda r: r["memo"])
    return rows


def plan(n: int, feed_path: Path, include_holds: bool):
    _ledger, posted, skipped = load_ledger()
    items = parse_items(feed_path)
    out = []
    skipped_rows = []
    for row in items:
        memo = row["memo"]
        if memo in posted:
            skipped_rows.append((memo, "already in ledger", posted[memo]))
            continue
        hold = memo in HOLDS
        row = dict(row)
        row["hold"] = hold
        row["hold_reason"] = HOLD_WHY.get(memo, "") if hold else ""
        row["ledger_youtube"] = "not posted"
        row["ledger_note"] = skipped.get(memo) or None
        if hold and not include_holds:
            skipped_rows.append((memo, "HOLD: " + row["hold_reason"], ""))
            continue
        out.append(row)
        if len(out) >= n:
            break
    return {
        "generated_et_zone": "America/Detroit",
        "feed": str(feed_path),
        "channel": CHANNEL,
        "playlist_id": PLAYLIST_ID,
        "playlist_url": PLAYLIST_URL,
        "requested": n,
        "count": len(out),
        "uploads_authorized": False,
        "note": (
            "Checklist only. Do not upload or publish until the website is "
            "finished and Edgar authorizes posting. This script never uploads."
        ),
        "episodes": out,
        "skipped_before_fill": skipped_rows,
    }


def emit_text(result):
    lines = [
        f"Edgar's Life YouTube manual-upload plan (no upload)",
        f"feed: {result['feed']}",
        f"channel: {result['channel']}  playlist: {result['playlist_id']}",
        f"requested: {result['requested']}  listed: {result['count']}",
        result["note"],
        "",
    ]
    if not result["episodes"]:
        lines.append("No eligible episodes remain in the feed (all posted or held).")
    for i, ep in enumerate(result["episodes"], 1):
        path = ep["file_path"] or "(local file not found — do not substitute another memo)"
        lines.append(f"{i}. {ep['item']}  hold={ep['hold']}" + (f" ({ep['hold_reason']})" if ep["hold"] else ""))
        lines.append(f"   file_path:    {path}")
        lines.append(f"   title:        {ep['title']}")
        lines.append(f"   description:  {ep['description']}")
        lines.append(f"   playlist:     {ep['playlist_id']}  {ep['playlist_url']}")
        if ep.get("enclosure_url"):
            lines.append(f"   enclosure:    {ep['enclosure_url']}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--n", type=int, default=DEFAULT_N, help="how many eligible episodes to list (default 10)")
    p.add_argument("--feed", help="path to feed-video.xml or feed.xml")
    p.add_argument("--json", action="store_true", dest="as_json", help="print JSON instead of text")
    p.add_argument("--include-holds", action="store_true", help="list held memos (still flagged; still do not upload)")
    args = p.parse_args(argv)
    if args.n < 1:
        raise SystemExit("yt_upload_plan.py: --n must be >= 1")
    feed = resolve_feed(args.feed)
    result = plan(args.n, feed, args.include_holds)
    if args.as_json:
        # skipped_before_fill tuples -> lists for JSON
        result = dict(result)
        result["skipped_before_fill"] = [
            {"memo": m, "reason": r, "url": u} for m, r, u in result["skipped_before_fill"]
        ]
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(emit_text(result), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
