#!/usr/bin/env python3
"""Protocol gate: enforces Edgar's Posting Protocol Ruling (Layer 1 only) before EVERY voice-memo dispatch.

    gate(memo, platform=None, plan=None, caller="cli", dry_run=True) -> {"decision": "PASS"|"BLOCK", "reasons": [...], ...}

Hard rules (from posting_protocol.json, which is sealed to the sha256 of the ruling's Layer 1 text):
  1. Select missing account slots in catalog order, respecting holds.
  2. Unavailable routes defer individually. Already-covered accounts cannot receive a duplicate.
Fails closed: a missing/altered ruling, an unreadable protocol file or any internal error is a BLOCK.
Every decision is appended to data/protocol-gate.jsonl; data/PROTOCOL_STATUS.json is the live indicator.
Never posts anything. Python 3.9 compatible.

CLI:
  protocol_gate.py check <memo> [--platform P] [--plan t1,t2,...] [--assume-routes] [--live-check]
  protocol_gate.py status
  protocol_gate.py routes
  protocol_gate.py rank [N]
"""
import csv, fcntl, hashlib, json, os, re, sys, tempfile, time
from datetime import datetime, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # voice-memo-bot
DATA = os.path.join(ROOT, "data")
PROTO_DIRS = [os.path.join(ROOT, "docs", "protocol"), os.path.expanduser("~/Desktop")]
LOG = os.path.join(DATA, "protocol-gate.jsonl")
STATUS = os.path.join(DATA, "PROTOCOL_STATUS.json")
DEDUPE = os.path.join(DATA, ".protocol-gate-last.json")
L1_BEGIN = "<!-- LAYER1:BEGIN -->"
L1_END = "<!-- LAYER1:END -->"


def now_et():
    return time.strftime("%Y-%m-%d %I:%M:%S %p ET").replace(" 0", " ")


def _sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def layer1_text(md):
    if md.count(L1_BEGIN) != 1 or md.count(L1_END) != 1:
        raise ValueError("ruling must contain exactly one %s ... %s block" % (L1_BEGIN, L1_END))
    a = md.index(L1_BEGIN) + len(L1_BEGIN)
    b = md.index(L1_END)
    if b <= a:
        raise ValueError("Layer 1 markers out of order")
    return md[a:b].strip("\n") + "\n"


def find_protocol():
    for d in PROTO_DIRS:
        pj = os.path.join(d, "posting_protocol.json")
        if os.path.isfile(pj):
            return d, pj
    raise FileNotFoundError("posting_protocol.json not found in %s" % PROTO_DIRS)


def load_protocol():
    d, pj = find_protocol()
    proto = json.load(open(pj, encoding="utf-8"))
    md_path = os.path.join(d, proto["ruling_file"])
    md = open(md_path, encoding="utf-8").read()
    got = _sha(layer1_text(md))
    want = proto["ruling_layer1_sha256"]
    return proto, {"protocol_file": pj, "ruling_file": md_path, "layer1_sha256": got,
                   "sealed_layer1_sha256": want, "sealed_ok": got == want}


# ------------------------------------------------------------------ ledgers (read-only)
def _read_jsonl(path):
    out = []
    try:
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                try:
                    out.append(json.loads(line))
                except ValueError:
                    pass
    except FileNotFoundError:
        pass
    return out


def _parse_ts(r):
    t = r.get("ts_et") or ""
    m = re.match(r"(\d{4}-\d{2}-\d{2}) (\d{1,2}:\d{2}) ([AP]M)", t)
    if m:
        try:
            return datetime.strptime("%s %s %s" % m.groups(), "%Y-%m-%d %I:%M %p")
        except ValueError:
            pass
    t = r.get("ts") or ""
    m = re.match(r"(\d{4}-\d{2}-\d{2})T(\d{2}:\d{2}:\d{2})([+-]\d{2}:\d{2}|Z)?", t)
    if m:
        try:
            dt = datetime.strptime(m.group(1) + " " + m.group(2), "%Y-%m-%d %H:%M:%S")
            off = m.group(3)
            if off and off != "Z":
                sign = 1 if off[0] == "+" else -1
                dt = dt - sign * timedelta(hours=int(off[1:3]), minutes=int(off[4:6]))
            # dt is now UTC; convert to box-local (Macs run America/Detroit)
            return dt + (datetime.fromtimestamp(0) - datetime.utcfromtimestamp(0))
        except ValueError:
            pass
    return None


def coverage(proto):
    """{memo: {target: evidence}}, {platform: last_post_datetime, evidence} from every Studio ledger."""
    pmap = proto["ledger_platform_to_target"]
    cov, last = {}, {}

    def mark(memo, platform, ev, dt=None):
        tgt = platform if platform in proto["targets"] else pmap.get(platform)
        if memo is None:
            return
        try:
            memo = int(memo)
        except (TypeError, ValueError):
            return
        if tgt:
            cov.setdefault(memo, {}).setdefault(tgt, ev)
        if dt and (platform not in last or dt > last[platform][0]):
            last[platform] = (dt, ev)

    try:
        pm = json.load(open(os.path.join(DATA, "posted-memos.json"), encoding="utf-8"))
        for m in pm.get("memos", []):
            for p, v in (m.get("posted") or {}).items():
                mark(m.get("memo"), p, "posted-memos.json %s" % (v.get("url") or ""))
    except (OSError, ValueError):
        pass
    for r in _read_jsonl(os.path.join(DATA, "vm-posting-audit.jsonl")):
        e = r.get("event") or ""
        if (e in {"posted", "posted_verified", "live", "repost_verified", "posted_live", "verified_live"}
                or (e in {"provenance", "provenance_correction", "ledger_correction", "caption_added_as_comment", "visibility_change"} and r.get("url"))):
            for mm in (r.get("memos") or [r.get("memo")]):
                mark(mm, r.get("platform"), "audit %s %s" % (r.get("ts_et", ""), r.get("url") or ""), _parse_ts(r) if e in {"posted", "posted_verified", "posted_live", "repost_verified"} else None)
        elif e.startswith("skipped_duplicate") and r.get("memo") is not None:
            plats = r.get("platforms") or []
            if isinstance(plats, str):
                plats = [s.strip().split(" ")[0] for s in plats.split(",")]
            for p in plats:
                mark(r.get("memo"), p, "audit %s %s" % (e, r.get("ts_et", "")))
    for path in proto.get("extra_results_ledgers", []):
        for r in _read_jsonl(os.path.expanduser(path)):
            if str(r.get("status", "")).upper() == "POSTED" and str(r.get("item", "")).startswith("vm"):
                try:
                    mm = int(r["item"][2:])
                except ValueError:
                    continue
                mark(mm, r.get("platform"), "results %s %s" % (r.get("ts", ""), r.get("permalink") or ""), _parse_ts(r))
    # podcast uploads (Apple / Spotify / YouTube podcast) from the podcast upload log
    try:
        ps = json.load(open(os.path.join(DATA, "podcast-upload-status.json"), encoding="utf-8"))
        for show, plats in (ps.get("shows") or {}).items():
            for p, v in plats.items():
                for u in v.get("uploads", []) or []:
                    for mm in (u.get("memos") or ([u["memo"]] if u.get("memo") is not None else [])):
                        mark(mm, "youtube_short" if p == "youtube" and (u.get("slot") == "youtube_short" or "/shorts/" in str(u.get("url_or_id", ""))) else "podcast_" + p, "podcast-upload-status %s %s" % (show, u.get("url_or_id", "")),
                             _parse_ts({"ts_et": u.get("uploaded_et", "")}))
    except (OSError, ValueError):
        pass
    for r in _read_jsonl(os.path.join(DATA, "verified-playlist-membership.jsonl")):
        mark(r["memo"], "podcast_youtube", "public playlist %s" % r["url"], _parse_ts(r))
    # The native publisher can finish before the general ledger is reconciled.
    from pathlib import Path
    native_dir = Path.home() / "tmp/vm-posts/gbotv1-podcast-20261210"
    for receipt in native_dir.glob("*/live.txt"):
        match = re.fullmatch(r"(short|spotify)([0-9]+)", receipt.parent.name)
        if match:
            url = receipt.read_text(encoding="utf-8").strip()
            tgt = "youtube_short" if match[1] == "short" else "podcast_spotify"
            if re.fullmatch(r"https://(?:www\.)?(?:youtube\.com/shorts/[\w-]+|open\.spotify\.com/episode/[A-Za-z0-9]+)(?:\?[^\s]*)?", url):
                mark(int(match[2]), tgt, "native public receipt %s" % url)
    return cov, last


def catalog():
    out = []
    try:
        with open(os.path.join(DATA, "ARCHIVE_CATALOG.csv"), encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                try:
                    out.append(int(row["position"]))
                except (KeyError, ValueError):
                    pass
    except OSError:
        pass
    return sorted(out)


def holds(proto):
    h = set(proto["selection"].get("hold_memos", []))
    try:
        sys.path.insert(0, HERE)
        import preflight as _pf
        h |= set(_pf.HOLDS) | set(_pf.GAPS)
    except Exception:
        pass
    return h


def routes(proto, last):
    win = timedelta(days=proto["routes"]["working_window_days"])
    now = datetime.now()
    out = {}
    for tgt, spec in proto["targets"].items():
        ov = proto["routes"]["overrides"].get(tgt)
        if ov and ov.get("status") == "WORKING" and ov.get("verified_on"):
            if now - datetime.fromisoformat(ov["verified_on"]) > win:
                ov = None
        if ov:
            out[tgt] = {"status": ov["status"], "evidence": ov["evidence"]}
            continue
        best = None
        for p in spec.get("ledger_platforms", []):
            if p in last and (best is None or last[p][0] > best[0]):
                best = last[p]
        if best and now - best[0] <= win:
            out[tgt] = {"status": "WORKING", "evidence": "last ledger post %s (%s)" % (best[0].strftime("%Y-%m-%d %I:%M %p ET"), best[1][:160])}
        elif best:
            out[tgt] = {"status": "NO_ROUTE", "evidence": "no ledger post within %d days; last %s" % (win.days, best[0].strftime("%Y-%m-%d %I:%M %p ET"))}
        else:
            fb = proto["routes"].get("no_dated_post_evidence", {}).get(tgt)
            out[tgt] = {"status": "NO_ROUTE", "evidence": fb or "no dated ledger post on this host and no driver on record"}
    return out


def ranking(proto, cov, hl):
    req = [t for t, s in proto["targets"].items() if s["required"]]
    partial, pool = [], []
    for m in catalog():
        if m in hl:
            continue
        have = cov.get(m, {})
        missing = [t for t in req if t not in have]
        if not missing:
            continue
        (partial if have else pool).append(m)
    return (sorted(partial + pool) if proto["selection"].get("order") == "catalog" else partial + pool), len(partial), len(pool)


# ------------------------------------------------------------------ the gate
def _write_status(proto, meta, decision=None, error=None):
    st = {}
    try:
        st = json.load(open(STATUS, encoding="utf-8"))
    except (OSError, ValueError):
        pass
    st.update({
        "schema": "voice-memo-bot.protocol-status/v1",
        "active": bool(meta and meta.get("sealed_ok")) and error is None,
        "protocol": (proto or {}).get("name", "Edgar's Posting Protocol Ruling"),
        "protocol_version": (proto or {}).get("version"),
        "ruling_layer1_sha256": (meta or {}).get("layer1_sha256"),
        "sealed_layer1_sha256": (meta or {}).get("sealed_layer1_sha256"),
        "ruling_file": (meta or {}).get("ruling_file"),
        "last_check_et": now_et(),
        "host": os.uname().nodename,
        "indicator": None,
    })
    if error:
        st["last_error"] = error
    if decision:
        st["last_decision"] = {k: decision[k] for k in ("ts_et", "memo", "platform", "caller", "decision", "reasons", "dry_run") if k in decision}
    st["indicator"] = ("PROTOCOL GATE ACTIVE · ruling %s · last %s %s" % ((st["ruling_layer1_sha256"] or "?")[:12], (st.get("last_decision") or {}).get("decision", "-"), st["last_check_et"])
                       if st["active"] else "PROTOCOL GATE FAIL-CLOSED · every voice-memo dispatch is blocked · %s" % (error or "Layer 1 sha mismatch"))
    with tempfile.NamedTemporaryFile("w", dir=os.path.dirname(STATUS), encoding="utf-8", delete=False) as fh:
        json.dump(st, fh, indent=1, ensure_ascii=False)
    os.replace(fh.name, STATUS)


def _log(row, dedupe_s):
    with open(DEDUPE + ".lock", "a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        return _append_decision(row, dedupe_s)


def _append_decision(row, dedupe_s):
    key = "%s|%s|%s|%s|%s" % (row.get("memo"), row.get("platform"), row.get("caller"), row["decision"], ";".join(row["reasons"]))
    try:
        last = json.load(open(DEDUPE, encoding="utf-8"))
    except (OSError, ValueError):
        last = {}
    t = time.time()
    if dedupe_s and last.get(key, 0) > t - dedupe_s:
        return False
    last = {k: v for k, v in last.items() if v > t - 3600}
    last[key] = t
    with tempfile.NamedTemporaryFile("w", dir=os.path.dirname(DEDUPE), encoding="utf-8", delete=False) as fh:
        json.dump(last, fh)
    os.replace(fh.name, DEDUPE)
    with open(LOG, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    return True


def gate(memo, platform=None, plan=None, caller="cli", dry_run=True, assume_routes=False, dedupe_s=600):
    row = {"ts_et": now_et(), "memo": memo, "platform": platform, "caller": caller, "dry_run": bool(dry_run),
           "decision": "BLOCK", "reasons": [], "skipped": [], "host": os.uname().nodename}
    proto = meta = None
    try:
        proto, meta = load_protocol()
        row["ruling_layer1_sha256"] = meta["layer1_sha256"]
        row["protocol_version"] = proto["version"]
        if not meta["sealed_ok"]:
            row["reasons"].append("RULING_CHANGED: Layer 1 sha %s != sealed %s (re-seal posting_protocol.json deliberately)" % (meta["layer1_sha256"][:12], meta["sealed_layer1_sha256"][:12]))
        if assume_routes and not dry_run:
            row["reasons"].append("ASSUME_ROUTES_REFUSED: --assume-routes is only allowed on a dry run")
            assume_routes = False
        row["assume_routes"] = bool(assume_routes)
        memo = int(memo)
        cov, last = coverage(proto)
        hl = holds(proto)
        rt = routes(proto, last)
        req = [t for t, s in proto["targets"].items() if s["required"]]
        opt = [t for t, s in proto["targets"].items() if not s["required"]]
        have = cov.get(memo, {})
        row["covered"] = sorted(have)
        missing_req = [t for t in req if t not in have]
        missing_opt = [t for t in opt if t not in have]
        row["missing_required"] = missing_req
        with open(os.path.join(DATA, "privacy-screen.v2.jsonl"), encoding="utf-8") as privacy_rows:
            screened = next((r for r in map(json.loads, privacy_rows) if r["memo"] == memo), None)
        if not screened or screened.get("decision") != "CLEAN" or not screened.get("words"):
            row["reasons"].append("CONTENT: positive speech and clean privacy review required")
        # 1. selection
        rank, n_partial, n_pool = ranking(proto, cov, hl)
        win = proto["selection"]["window"]
        row["selection"] = {"rank": (rank.index(memo) + 1) if memo in rank else None, "window": win,
                            "partly_covered": n_partial, "unpublished_pool": n_pool, "top": rank[:min(win, 25)]}
        if memo in hl:
            row["reasons"].append("SELECTION: memo %d is an owner hold / pending-decision gap" % memo)
        elif not missing_req and not missing_opt:
            row["reasons"].append("SELECTION: memo %d already covers the full matrix" % memo)
        elif memo not in rank and not missing_req:
            row["reasons"].append("SELECTION: memo %d has every required target; only skip-if-blocked targets remain" % memo)
        elif memo not in rank:
            row["reasons"].append("SELECTION: memo %d is not in the archive catalog" % memo)
        elif rank.index(memo) >= win:
            row["reasons"].append("SELECTION: memo %d is #%d in the coverage-gap ranking, outside the window of %d (gap-fill order starts %s)"
                                  % (memo, rank.index(memo) + 1, win, ", ".join(str(x) for x in rank[:5])))
        # 2. platform matrix
        pmap = proto["ledger_platform_to_target"]
        def target(name):
            return name if name in proto["targets"] else pmap.get(name)
        requested = list(dict.fromkeys(target(t) for t in plan)) if plan is not None else missing_req + missing_opt
        if None in requested:
            row["reasons"].append("DISPATCH: plan includes an unknown account")
        chosen = [t for t in requested if t is not None and t not in have]
        row["ready"] = [t for t in chosen if assume_routes or rt[t]["status"] == "WORKING"]
        row["deferred"] = {t: rt[t]["evidence"] for t in missing_req + missing_opt if not assume_routes and rt[t]["status"] != "WORKING"}
        row["skipped"] = [t + ": " + why for t, why in row["deferred"].items() if t in opt]
        if platform:
            tgt = target(platform)
            import preflight
            if platform in preflight.PLATFORMS:
                reservation = preflight.audit_refusals().get((memo, platform))
                if reservation and tgt not in have:
                    row["reasons"].append("DISPATCH: account ledger records a prior outcome or a hold; reconcile before dispatch")
            if not tgt:
                row["reasons"].append("DISPATCH: unknown account %s" % platform)
            elif tgt in have:
                row["reasons"].append("DISPATCH: memo %d already covered on %s (%s)" % (memo, tgt, have[tgt][:120]))
            elif tgt not in requested:
                row["reasons"].append("DISPATCH: account %s omitted from this plan" % tgt)
            elif tgt in row["deferred"]:
                row["reasons"].append("DISPATCH: %s deferred (%s)" % (tgt, row["deferred"][tgt]))
        elif not row["ready"]:
            row["reasons"].append("DISPATCH: no requested missing account has a working route")
        if not row["reasons"]:
            row["decision"] = "PASS"
    except Exception as e:  # fail closed
        row["reasons"].append("GATE_ERROR (fail closed): %s: %s" % (type(e).__name__, str(e)[:200]))
    if row["decision"] == "BLOCK":
        row["ready"] = []
    _log(row, dedupe_s if caller != "cli" else 0)
    try:
        _write_status(proto, meta, row, None if meta and meta.get("sealed_ok") else (row["reasons"][0] if row["reasons"] else "protocol not loaded"))
    except Exception:
        pass
    return row


def apply_to_preflight(memo, out, caller="preflight.check"):
    """Hook for scripts/preflight.check: turn every OK into REFUSE when the gate blocks this memo/platform."""
    res = {}
    for p, v in out.items():
        if not v.startswith("OK"):
            res[p] = v
            continue
        d = gate(memo, platform=p, caller=caller, dry_run=True)
        res[p] = v if d["decision"] == "PASS" else "REFUSE: PROTOCOL_GATE " + "; ".join(d["reasons"])[:400]
    return res


def _main(a):
    if not a or a[0] in ("-h", "--help"):
        print(__doc__); return 2
    if a[0] == "status":
        proto, meta = load_protocol(); _write_status(proto, meta, None, None if meta["sealed_ok"] else "Layer 1 sha mismatch")
        print(open(STATUS, encoding="utf-8").read()); return 0
    if a[0] == "routes":
        proto, _ = load_protocol(); _, last = coverage(proto)
        print(json.dumps(routes(proto, last), indent=1, ensure_ascii=False)); return 0
    if a[0] == "rank":
        proto, _ = load_protocol(); cov, _ = coverage(proto)
        r, n1, n2 = ranking(proto, cov, holds(proto)); n = int(a[1]) if len(a) > 1 else 25
        print(json.dumps({"partly_covered": n1, "unpublished_pool": n2, "top": r[:n]})); return 0
    if a[0] == "check":
        memo = int(a[1]); plat = None; plan = None
        if "--platform" in a: plat = a[a.index("--platform") + 1]
        if "--plan" in a: plan = a[a.index("--plan") + 1].split(",")
        d = gate(memo, platform=plat, plan=plan, caller="cli", dry_run="--live-check" not in a, assume_routes="--assume-routes" in a)
        d = dict(d); d["selection"] = dict(d.get("selection") or {}); d["selection"]["top"] = (d["selection"].get("top") or [])[:10]
        print(json.dumps(d, indent=1, ensure_ascii=False))
        return 0 if d["decision"] == "PASS" else 1
    print(__doc__); return 2


if __name__ == "__main__":
    sys.exit(_main(sys.argv[1:]))
