#!/usr/bin/env python3
"""Passage Studies 69 — v2 narrated render (720x1280, 24 fps, H.264 + AAC) plus a podcast .m4a.

Per episode: three panels, each over one approved Collage photo with a slow zoom, the episode's
text (in the narration language) on an editorial card, the ElevenLabs narration over the v1
composed score (ducked). Panel timing follows the narration: each panel gets a share of the
voice's length in proportion to its text, plus a short lead-in and a tail.

Usage (venv with Pillow + NumPy, FFmpeg on PATH):
  .venv/bin/python render_v2.py --n 2 --voice voice/002.mp3 --photos a.jpg b.jpg c.jpg --out out/
Inputs: translations.json (voice-memo-bot series/passage-studies-69), the v1 film for its score.
"""
import argparse, hashlib, json, os, subprocess, tempfile
from PIL import Image, ImageDraw, ImageFont

HOME = os.path.expanduser("~")
SERIES = os.path.join(HOME, "Library/Mobile Documents/com~apple~CloudDocs/Passage Studies 69")
KIT = os.path.join(HOME, "Desktop/bot-repos/voice-memo-bot/series/passage-studies-69")
W, H, FPS = 720, 1280, 24
LEAD, TAIL = 0.6, 1.6
INK, CARD, SUB, WHITE = "#1d1b18", (246, 240, 228, 232), "#6b6358", "#ffffff"
AV = "/System/Library/Fonts/Avenir Next.ttc"


def font(size, idx=0, path=AV):
    return ImageFont.truetype(path, size, idx)


def wrap(text, f, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if f.getlength(t) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def overlay(ep, k, out_png):
    """Transparent 720x1280 layer: header, title, panel card."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    # top and bottom shade for legibility
    for y in range(260):
        a = int(150 * (1 - y / 260))
        d.line((0, y, W, y), fill=(0, 0, 0, a))
    d.text((56, 64), "Passage Studies", font=font(26, 2), fill=WHITE, anchor="lt")
    d.text((W - 56, 70), f"FILM  {ep['n']:03d} / 069", font=font(17, 0, "/System/Library/Fonts/Menlo.ttc"), fill=WHITE, anchor="rt")
    tf = font(40, 2)
    for j, line in enumerate(wrap(ep["title"], tf, W - 112)[:3]):
        d.text((56, 112 + j * 48), line, font=tf, fill=WHITE, anchor="lt")
    # panel card
    bf = font(35, 0)
    lines = wrap(ep["panels"][k], bf, W - 152)
    lead = 44
    card_h = 70 + len(lines) * lead + 70
    top = H - 96 - card_h
    d.rounded_rectangle((40, top, W - 40, H - 96), radius=18, fill=CARD)
    for j, line in enumerate(lines):
        d.text((76, top + 44 + j * lead), line, font=bf, fill=INK, anchor="lt")
    d.text((76, H - 96 - 46), ep["author"], font=font(22, 1), fill=SUB, anchor="lt")
    d.text((W - 76, H - 96 - 44), f"{k + 1:02d} : 03", font=font(17, 0, "/System/Library/Fonts/Menlo.ttc"), fill=SUB, anchor="rt")
    im.save(out_png)


def probe_seconds(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                         capture_output=True, text=True, check=True).stdout.strip()
    return float(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, required=True)
    ap.add_argument("--voice", required=True)
    ap.add_argument("--photos", nargs=3, required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--score-volume", type=float, default=0.18)
    a = ap.parse_args()

    tr = {e["n"]: e for e in json.load(open(os.path.join(KIT, "translations.json"), encoding="utf-8"))["episodes"]}
    meta = {e["n"]: e for e in json.load(open(os.path.join(KIT, "episodes.json"), encoding="utf-8"))["episodes"]}
    ep = dict(tr[a.n], author=meta[a.n]["author"])
    voice_s = probe_seconds(a.voice)
    chars = [len(p) for p in ep["panels"]]
    shares = [voice_s * c / sum(chars) for c in chars]
    durs = [LEAD + shares[0], shares[1], shares[2] + TAIL]
    total = sum(durs)
    os.makedirs(a.out, exist_ok=True)
    film = os.path.join(SERIES, "films", f"{a.n:03d}.mp4")

    with tempfile.TemporaryDirectory(prefix=f"ps{a.n:03d}-") as tmp:
        args = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"]
        chain = []
        for k in range(3):
            png = os.path.join(tmp, f"ov{k}.png")
            overlay(ep, k, png)
            frames = round(durs[k] * FPS)
            args += ["-loop", "1", "-framerate", str(FPS), "-t", f"{durs[k]:.3f}", "-i", a.photos[k],
                     "-loop", "1", "-framerate", str(FPS), "-t", f"{durs[k]:.3f}", "-i", png]
            zin = "1.0+0.0007*on" if k % 2 == 0 else "1.10-0.0007*on"
            chain.append(
                f"[{2*k}:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,"
                f"zoompan=z='{zin}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS},"
                f"trim=end_frame={frames},setpts=N/{FPS}/TB[bg{k}];"
                f"[bg{k}][{2*k+1}:v]overlay=0:0:format=auto,format=yuv420p,"
                f"fade=t=in:st=0:d=0.25,fade=t=out:st={max(durs[k]-0.25,0):.3f}:d=0.25[v{k}]")
        args += ["-i", a.voice, "-stream_loop", "-1", "-i", film]
        chain.append("[v0][v1][v2]concat=n=3:v=1:a=0[v]")
        chain.append(f"[6:a]adelay={int(LEAD*1000)}|{int(LEAD*1000)},apad,atrim=0:{total:.3f}[vo]")
        chain.append(f"[7:a]atrim=0:{total:.3f},volume={a.score_volume},afade=t=out:st={total-1.2:.3f}:d=1.2[sc]")
        chain.append("[vo][sc]amix=inputs=2:normalize=0:duration=first,aresample=48000[a]")
        mp4 = os.path.join(a.out, f"{a.n:03d}.mp4")
        args += ["-filter_complex", ";".join(chain), "-map", "[v]", "-map", "[a]", "-t", f"{total:.3f}",
                 "-c:v", "h264_videotoolbox", "-b:v", "4M", "-profile:v", "high", "-pix_fmt", "yuv420p",
                 "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-map_metadata", "-1", mp4]
        subprocess.run(args, check=True)
    m4a = os.path.join(a.out, f"{a.n:03d}.m4a")
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", mp4, "-vn", "-c:a", "copy", m4a], check=True)
    rec = {"n": a.n, "lang": ep["lang"], "voice": ep["voice"], "seconds": round(total, 2), "voice_seconds": round(voice_s, 2),
           "panel_seconds": [round(x, 2) for x in durs], "photos": [os.path.basename(p) for p in a.photos],
           "mp4_sha256": hashlib.sha256(open(mp4, "rb").read()).hexdigest(),
           "m4a_sha256": hashlib.sha256(open(m4a, "rb").read()).hexdigest()}
    print(json.dumps(rec))


if __name__ == "__main__":
    main()
