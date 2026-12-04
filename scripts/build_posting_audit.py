#!/usr/bin/env python3
"""Build the voice-memo posting audit (write-forward, read-only on sources).

Merges every known voice-memo posting ledger into one per-memo, per-platform
audit. Never invents a URL or status: a platform is "posted" only when a
source records it as posted; otherwise "missing" (no posted record in any
source) and the ledger's own non-posted state is kept as a note.

Usage: build_posting_audit.py --out-json PATH --out-md PATH [source flags]
Refuses to overwrite an existing output file.
"""
from __future__ import annotations
import argparse, csv, hashlib, json, os, re, sys, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ET = ZoneInfo("America/Detroit")
PLATFORMS = [
    ("x", "X @pornotheologist"),
    ("facebook", "Facebook AntiGod NotGod (page)"),
    ("instagram_pure_atheologist", "Instagram @pure_atheologist"),
    ("instagram_edgar.dela.cruz", "Instagram @edgar.dela.cruz"),
    ("threads", "Threads @pure_atheologist"),
    ("bluesky", "Bluesky edgarinthemoment.bsky.social"),
    ("truthsocial", "Truth Social @daidalos"),
    ("youtube", "YouTube @Daidalos_Zeus"),
]
PKEYS = [p for p, _ in PLATFORMS]
PARITY_MAP = {"x": "x", "ig_pure": "instagram_pure_atheologist", "ig_edgar": "instagram_edgar.dela.cruz",
              "facebook": "facebook", "threads": "threads", "bluesky": "bluesky", "truth": "truthsocial",
              "youtube": "youtube"}
AUDIT_MAP = {"x": "x", "instagram_pure_atheologist": "instagram_pure_atheologist",
             "instagram_edgar.dela.cruz": "instagram_edgar.dela.cruz", "facebook": "facebook",
             "threads": "threads", "bluesky": "bluesky", "truth_social": "truthsocial", "youtube": "youtube"}
HOLDS = {119: "owner hold: SSN flag (do not post further without Edgar)",
         141: "hold until website and file copies are done",
         155: "hold until website and file copies are done",
         99: "vm_holds 99 (owner hold)"}
OTHER_HOLD_NOTES = {91: "owner hold (posted-memos.json summary.owner_holds)",
                    16: "owner-skipped (near-silent); live on Facebook only per posted-memos.json"}
MISSING_PACKS = [197, 203, 207, 208, 210, 246]
OUT_OF_ORDER = [195, 252, 254]  # posted-memos.json summary.out_of_order_early_posts
FEED_URL = "https://de0la0cruz.github.io/edgars-life-feed/feed.xml"
FEED_VIDEO_URL = "https://de0la0cruz.github.io/edgars-life-feed/feed-video.xml"
PLAYLIST_ID = "PLG-BcFpFBY4o"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def norm_url(u):
    return (u or "").strip().rstrip("/")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--posted-memos", required=True)
    ap.add_argument("--catalog", required=True)
    ap.add_argument("--studio-state", required=True)
    ap.add_argument("--box-posted", required=True)
    ap.add_argument("--box-parity", required=True)
    ap.add_argument("--box-audit-csv", required=True)
    ap.add_argument("--mini-results", required=True)
    ap.add_argument("--studio-results", required=True)
    ap.add_argument("--feed", required=True)
    ap.add_argument("--feed-video", required=True)
    ap.add_argument("--playlist-html", required=True)
    ap.add_argument("--source-label", action="append", default=[],
                    help="key=human label (where the copy came from)")
    ap.add_argument("--max-memo", type=int, default=254)
    ap.add_argument("--out-json", required=True)
    ap.add_argument("--out-md", required=True)
    a = ap.parse_args()
    for o in (a.out_json, a.out_md):
        if Path(o).exists():
            sys.exit(f"refusing to overwrite existing {o} (write-forward)")
    labels = dict(s.split("=", 1) for s in a.source_label)
    L = lambda k: labels.get(k, k)

    catalog = {int(r["position"]): r for r in csv.DictReader(open(a.catalog, encoding="utf-8"))}
    # cell[(memo, platform)] = {"posted_urls": {url: [srcs]}, "posted_nourl_srcs": [], "notes": []}
    cells = {}
    def cell(n, p):
        return cells.setdefault((n, p), {"urls": {}, "nourl": [], "notes": []})
    def add_post(n, p, url, src):
        c = cell(n, p)
        u = norm_url(url)
        if u:
            c.setdefault("orig", {}).setdefault(u, (url or "").strip())
            c["urls"].setdefault(u, [])
            if src not in c["urls"][u]:
                c["urls"][u].append(src)
        elif src not in c["nourl"]:
            c["nourl"].append(src)
    def add_note(n, p, note):
        c = cell(n, p)
        if note not in c["notes"]:
            c["notes"].append(note)

    titles = {}
    # A. voice-memo-bot data/posted-memos.json
    pm = json.load(open(a.posted_memos, encoding="utf-8"))
    for m in pm["memos"]:
        n = int(m["memo"]); titles[n] = m.get("title") or titles.get(n)
        for p, v in (m.get("posted") or {}).items():
            add_post(n, p, v.get("url"), L("posted_memos") + (f" (<- {v['src']})" if v.get("src") else ""))
        for p, v in (m.get("not_posted") or {}).items():
            add_note(n, p, f"{L('posted_memos')}: {v.get('s')}" + (f" ({v['why']})" if v.get("why") else ""))
    # B. Studio AGNG-Posting state.json (voice_memo items)
    st = json.load(open(a.studio_state, encoding="utf-8"))
    for it in st["items"]:
        if it.get("kind") != "voice_memo":
            continue
        n = int(it["n"]); titles.setdefault(n, it.get("title"))
        for p, v in (it.get("status") or {}).items():
            if v.get("s") == "posted":
                add_post(n, p, v.get("url"), L("studio_state"))
            elif v.get("s") in ("claimed", "uncertain", "failed"):
                add_note(n, p, f"{L('studio_state')}: {v.get('s')}" + (f" {v.get('note','')}" if v.get('note') else ""))
    # C. box posted.jsonl
    for line in open(a.box_posted, encoding="utf-8"):
        if not line.strip():
            continue
        r = json.loads(line)
        pos = r.get("position")
        mid = r.get("memo_id", "")
        plat = r.get("platform")
        if plat == "instagram":
            plat = "instagram_pure_atheologist" if "pure" in (r.get("account") or "") else None
        if plat not in PKEYS:
            continue
        if pos is None:
            if mid in ("vm002", "vm002-verbatim", "vm002-v3"):
                pos = 1  # Brené Brown = catalog position 1 (see NOTE rows in posted.jsonl)
                extra = f" [memo_id {mid}]"
            else:
                continue  # vm001 = I-75 posted out of order; not mapped to a catalog position
        else:
            extra = ""
        pos = int(pos)
        if r.get("status") == "POSTED":
            add_post(pos, plat, r.get("permalink"), L("box_posted") + extra)
        else:
            add_note(pos, plat, f"{L('box_posted')}: {r.get('status')}{extra}")
    # D. box PARITY.csv (2026-11-25 snapshot)
    for r in csv.DictReader(open(a.box_parity, encoding="utf-8")):
        try:
            n = int(r["position"])
        except ValueError:
            continue
        for col, p in PARITY_MAP.items():
            s = r.get(col, "")
            if s in ("POSTED", "POSTED_BROKEN"):
                add_post(n, p, r.get(col + "_url"), L("box_parity") + (" [POSTED_BROKEN]" if s == "POSTED_BROKEN" else ""))
            elif s and s != "MISSING":
                add_note(n, p, f"{L('box_parity')}: {s}")
    # E. box POSTING_AUDIT.csv: only PASS cells count as posted
    for r in csv.DictReader(open(a.box_audit_csv, encoding="utf-8")):
        try:
            n = int(r["position"])
        except ValueError:
            continue
        for col, p in AUDIT_MAP.items():
            v = (r.get(col) or "").strip()
            if v.startswith("PASS"):
                m = re.search(r"https?://\S+", v)
                add_post(n, p, m.group(0) if m else "", L("box_audit_csv"))
    # F. AGNG-Posting results.jsonl (Mini, Studio)
    for key, path in (("mini_results", a.mini_results), ("studio_results", a.studio_results)):
        for line in open(path, encoding="utf-8"):
            if not line.strip():
                continue
            r = json.loads(line)
            m = re.match(r"vm(\d+)$", r.get("item", ""))
            if not m or r.get("platform") not in PKEYS:
                continue
            n = int(m.group(1))
            if r.get("status") == "POSTED":
                add_post(n, r["platform"], r.get("permalink"), L(key) + (f" {r.get('ts_et','')}" if r.get("ts_et") else ""))
            else:
                add_note(n, r["platform"], f"{L(key)}: {r.get('status')} {r.get('ts_et','')}".strip())
    # G. Live podcast feeds
    feeds = {}
    for key, path, url in (("feed", a.feed, FEED_URL), ("feed_video", a.feed_video, FEED_VIDEO_URL)):
        t = open(path, encoding="utf-8").read()
        d = {}
        for it in re.findall(r"<item>(.*?)</item>", t, re.S):
            g = re.search(r"<guid[^>]*>(.*?)</guid>", it)
            mm = re.search(r"vm(\d+)", g.group(1) if g else "")
            if not mm:
                continue
            enc = re.search(r'<enclosure[^>]*url="([^"]+)"', it)
            ep = re.search(r"<itunes:episode>(\d+)<", it)
            d[int(mm.group(1))] = {"guid": g.group(1), "enclosure": enc.group(1) if enc else "",
                                   "episode": int(ep.group(1)) if ep else None}
        explicit = re.findall(r"<itunes:explicit>(.*?)<", t)
        feeds[key] = {"url": url, "items": d, "channel_explicit": explicit[0] if explicit else None}
    # H. YouTube playlist public page
    ph = open(a.playlist_html, encoding="utf-8", errors="replace").read()
    pl_alert = re.search(r'"alertRenderer":\{"type":"(\w+)","text":\{"runs":\[\{"text":"([^"]+)"', ph)
    pl_vids = sorted(set(re.findall(r'"videoId":"([\w-]{11})"', ph)))
    playlist = {"id": PLAYLIST_ID, "url": f"https://www.youtube.com/playlist?list={PLAYLIST_ID}",
                "public_fetch_alert": (pl_alert.group(2) if pl_alert else None),
                "public_video_ids_seen": len(pl_vids)}
    pl_known = not pl_alert and pl_vids

    max_n = max([a.max_memo] + [n for (n, _p) in cells])
    memos = []
    for n in range(1, max_n + 1):
        cat = catalog.get(n, {})
        row = {"memo": n, "item": f"vm{n:03d}", "title": titles.get(n) or cat.get("title") or None,
               "title_source": ("posted-memos.json/state.json" if titles.get(n) else ("ARCHIVE_CATALOG.csv" if cat.get("title") else None)),
               "date_et": cat.get("date_et") or None, "hold": HOLDS.get(n) or OTHER_HOLD_NOTES.get(n),
               "missing_pack": n in MISSING_PACKS, "platforms": {}}
        for p in PKEYS:
            c = cells.get((n, p), {"urls": {}, "nourl": [], "notes": []})
            if c["urls"] or c["nourl"]:
                urls = list(c["urls"].items())
                # primary = URL backed by the most sources
                urls.sort(key=lambda kv: -len(kv[1]))
                orig = c.get("orig", {})
                urls = [(orig.get(u, u), s) for u, s in urls]
                ent = {"status": "posted", "url": urls[0][0] if urls else None,
                       "sources": (urls[0][1] if urls else []) + c["nourl"]}
                if len(urls) > 1:
                    ent["other_reported_urls"] = [{"url": u, "sources": s} for u, s in urls[1:]]
            else:
                ent = {"status": "missing", "url": None,
                       "sources": ["no posted record in any audited source"]}
            if c["notes"]:
                ent["ledger_notes"] = c["notes"]
            row["platforms"][p] = ent
        f = feeds["feed"]["items"].get(n); fv = feeds["feed_video"]["items"].get(n)
        row["podcast_rss"] = ({"status": "posted", "url": f["enclosure"], "episode": f["episode"], "guid": f["guid"],
                               "sources": [f"live {FEED_URL} fetched 2026-12-04"]} if f else
                              {"status": "missing", "url": None, "sources": [f"not in live {FEED_URL} (2026-12-04)"]})
        row["podcast_rss_video"] = ({"status": "posted", "url": fv["enclosure"], "episode": fv["episode"], "guid": fv["guid"],
                                     "sources": [f"live {FEED_VIDEO_URL} fetched 2026-12-04"]} if fv else
                                    {"status": "missing", "url": None, "sources": [f"not in live {FEED_VIDEO_URL} (2026-12-04)"]})
        row["youtube_playlist"] = {"status": "unknown", "url": None, "sources": [
            f"public fetch of {playlist['url']} on 2026-12-04 returned: {playlist['public_fetch_alert'] or 'no alert'}; "
            "no per-episode ledger of playlist contents exists"]}
        row["platforms_posted"] = sum(1 for p in PKEYS if row["platforms"][p]["status"] == "posted")
        memos.append(row)

    per_platform = {}
    for p, label in PLATFORMS + [("podcast_rss", "Edgar's Life podcast RSS (feed.xml)")]:
        posted = [m["memo"] for m in memos if (m["platforms"].get(p) or m.get(p) or {}).get("status") == "posted"]
        last = max(posted) if posted else None
        gaps = [n for n in range(1, (last or 0) + 1) if n not in posted]
        per_platform[p] = {"label": label, "posted_count": len(posted), "last_memo_posted": last,
                           "gap_count": len(gaps), "gaps": gaps,
                           "gaps_excluding_holds": [g for g in gaps if g not in HOLDS and g not in OTHER_HOLD_NOTES],
                           "posted_above_contiguous_run": []}
        # contiguous run from 1
        k = 0
        while (k + 1) in posted:
            k += 1
        per_platform[p]["contiguous_through"] = k
        seq = [n for n in posted if n not in OUT_OF_ORDER]
        lis = max(seq) if seq else None
        sg = [n for n in range(1, (lis or 0) + 1) if n not in posted]
        per_platform[p]["last_in_sequence_memo"] = lis
        per_platform[p]["out_of_order_posted"] = [n for n in posted if n in OUT_OF_ORDER]
        per_platform[p]["gaps_below_last_in_sequence"] = sg
        per_platform[p]["gaps_below_last_in_sequence_excluding_holds"] = [g for g in sg if g not in HOLDS and g not in OTHER_HOLD_NOTES]
    per_platform["youtube_playlist"] = {"label": f"YouTube playlist {PLAYLIST_ID}", "status": "unknown",
                                        "detail": playlist}
    now = datetime.datetime.now(ET)
    out = {
        "schema": "vmb.posting-audit.v1",
        "generated_et": now.strftime("%Y-%m-%d %I:%M %p ET (America/Detroit)"),
        "rules": "Write-forward. posted = at least one source records a POSTED status for that memo/platform. "
                 "missing = no audited source records it as posted (ledger notes kept). unknown = no source can say. "
                 "No URL or status was invented.",
        "platforms": [{"key": p, "label": l} for p, l in PLATFORMS],
        "holds": {str(k): v for k, v in HOLDS.items()},
        "other_hold_notes": {str(k): v for k, v in OTHER_HOLD_NOTES.items()},
        "missing_packs": MISSING_PACKS,
        "out_of_order_early_posts": OUT_OF_ORDER,
        "podcast_feeds": {k: {"url": v["url"], "items": len(v["items"]), "channel_itunes_explicit": v["channel_explicit"]}
                          for k, v in feeds.items()},
        "youtube_playlist": playlist,
        "sources": [{"key": k, "label": L(k), "sha256": sha(getattr(a, k.replace('-', '_')))} for k in
                    ["posted_memos", "catalog", "studio_state", "box_posted", "box_parity", "box_audit_csv",
                     "mini_results", "studio_results", "feed", "feed_video", "playlist_html"]],
        "per_platform": per_platform,
        "memos": memos,
    }
    Path(a.out_json).write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    Path(a.out_md).write_text(render_md(out), encoding="utf-8")


def render_md(o):
    ab = {"x": "X", "facebook": "FB", "instagram_pure_atheologist": "IG pure", "instagram_edgar.dela.cruz": "IG edgar",
          "threads": "Threads", "bluesky": "Bsky", "truthsocial": "Truth", "youtube": "YT"}
    L = []
    L.append("# Voice-memo posting audit — 2026-12-04\n")
    L.append(f"Generated: {o['generated_et']}. Machine-readable twin: `data/posting-audit-2026-12-04.json`.\n")
    L.append(o["rules"] + "\n")
    L.append("## Sources merged\n")
    for s in o["sources"]:
        L.append(f"- **{s['key']}**: {s['label']} (sha256 `{s['sha256'][:16]}…`)")
    L.append("\nNot voice-memo ledgers (checked, out of scope): Mini `~/Desktop/AGNG Rhizome Publishing Audit/` and Air "
             "`~/Desktop/Autoposting/` (AGNG Rhizome 001–100 series); `~/Desktop/Capp0/PUBLICATION STATUS.txt` "
             "(Capp0 French 100-episode series); GbotAR0 `apps/social-posting` (README only); Chaucer ledgers "
             "(cosmos/contact/activity, no per-memo post records).\n")
    L.append("## Per platform: last memo posted and gaps\n")
    L.append("Out-of-order early posts 195, 252 and 254 are reported separately; the in-sequence columns ignore them.\n")
    L.append("| Platform | Posted | Last in sequence | Gaps below it | …excl. holds | Out-of-order posted | Absolute last | Gaps below absolute last |")
    L.append("|---|---:|---:|---:|---:|---|---:|---:|")
    for p, v in o["per_platform"].items():
        if "posted_count" not in v:
            continue
        L.append(f"| {v['label']} | {v['posted_count']} | {v['last_in_sequence_memo'] or '—'} | "
                 f"{len(v['gaps_below_last_in_sequence'])} | {len(v['gaps_below_last_in_sequence_excluding_holds'])} | "
                 f"{', '.join(map(str, v['out_of_order_posted'])) or '—'} | {v['last_memo_posted'] or '—'} | {v['gap_count']} |")
    pl = o["youtube_playlist"]
    L.append(f"| YouTube playlist {pl['id']} | unknown | unknown | — | — | — | unknown | — |\n")
    L.append(f"YouTube playlist note: public fetch of {pl['url']} on 2026-12-04 returned \"{pl['public_fetch_alert']}\" "
             "(private, unprocessed, or the stored id is incomplete). No source lists its episodes, so every memo is `unknown` there.\n")
    L.append("### Gap lists\n")
    for p, v in o["per_platform"].items():
        if "gaps" in v:
            L.append(f"- **{v['label']}** (last in sequence {v['last_in_sequence_memo']}): " + (", ".join(map(str, v["gaps_below_last_in_sequence"])) or "none"))
    L.append("\nHolds: " + "; ".join(f"{k}: {v}" for k, v in o["holds"].items()) + ". Other: " +
             "; ".join(f"{k}: {v}" for k, v in o["other_hold_notes"].items()) + ".")
    L.append("Missing video packs (must be rebuilt before posting): " + ", ".join(map(str, o["missing_packs"])) + ".\n")
    L.append("## Per memo (only memos posted somewhere, on hold, or with a missing pack)\n")
    L.append("✓ = posted (linked when a source has the URL), · = missing, ? = unknown. RSS = Edgar's Life feed.xml; PL = playlist " + pl["id"] + ".\n")
    L.append("| # | Title | " + " | ".join(ab[p] for p in ab) + " | RSS | PL | note |")
    L.append("|---|---|" + "---|" * (len(ab) + 3))
    for m in o["memos"]:
        if not (m["platforms_posted"] or m["hold"] or m["missing_pack"] or m["podcast_rss"]["status"] == "posted"):
            continue
        cells = []
        for p in ab:
            e = m["platforms"][p]
            cells.append((f"[✓]({e['url']})" if e["url"] else "✓") if e["status"] == "posted" else "·")
        r = m["podcast_rss"]
        cells.append("✓" if r["status"] == "posted" else "·")
        cells.append("?")
        note = []
        if m["hold"]: note.append("HOLD: " + m["hold"])
        if m["missing_pack"]: note.append("missing pack")
        title = (m["title"] or "").replace("|", "/")
        L.append(f"| {m['memo']} | {title} | " + " | ".join(cells) + " | " + "; ".join(note) + " |")
    L.append("\nSource attribution for each cell (and any alternate URLs or ledger notes) is in the JSON file.\n")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    main()
