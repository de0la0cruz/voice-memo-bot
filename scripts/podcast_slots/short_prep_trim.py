# prep_short.py memo -> builds short<memo>/ from shorts-window prepared Short (write-forward; refuses overwrite)
import sys,json,csv,shutil,base64,hashlib,subprocess
from pathlib import Path
memo=int(sys.argv[1]); H=Path.home(); B=H/"tmp/vm-posts"
od=B/f"gbotv1-podcast-20261210/short{memo}"; od.mkdir()
src=B/f"shorts-window-20261210/outputs/{memo:04d}"
rec=json.load(open(src/"Preparation record.json"))
assert rec["status"].startswith("prepared_local") and rec.get("screening")=="CLEAN", rec["status"]
vid=od/f"vm{memo}_short.mp4"
subprocess.run(["ffmpeg","-nostdin","-v","error","-n","-i",str(src/"YouTube Short.mp4"),"-t","175","-c:v","libx264","-preset","medium","-crf","20","-c:a","copy","-movflags","+faststart",str(vid)],check=True)
data=vid.read_bytes(); sha=hashlib.sha256(data).hexdigest()
row=[r for r in csv.DictReader(open(H/"Desktop/voice-memo-bot/data/ARCHIVE_CATALOG.csv")) if r['position']==str(memo)][0]
title=f"{row['title']} — Voice Memo {memo} #Shorts"; assert len(title)<=100
desc=(src/"Full description.txt").read_text().strip(); assert len(desc)<=5000 and '<' not in desc and '>' not in desc
(od/"title.txt").write_text(title+"\n"); (od/"desc.txt").write_text(desc+"\n")
y=B/"vmb1-yt243-20261210"
for f in ["peek.scpt","create.js","clickupload.js","next.js","public.js","publish.js","anyway.js","anywaystate.js","ytdlg.js","url.js","vis.js","probefocus.js"]:
    shutil.copy(y/f, od/f)
J=json.dumps
fill=(y/"fill.js").read_text(); j=fill.index('function setBox')
(od/"fill.js").write_text('(function(){\nvar title=%s;\nvar desc=%s;\n' % (J(title),J(desc)) + fill[j:])
first=desc.split("\n")[0][:30]; date=desc.strip().split("\n")[-1].rstrip(".")
chk=(y/"ytcheck.js").read_text().replace('"Voice Memo 243"',J(f"Voice Memo {memo} #Shorts")).replace('"You need to be stupid! You don"',J(first)).replace('"Voice memo, May 20, 2019"',J(date))
assert J(first) in chk and J(date) in chk; (od/"ytcheck.js").write_text(chk)
(od/"has.js").write_text('(function(){var b=document.body.innerText||"";return "has=%d:"+(b.indexOf(%s)>=0)+" rawname="+(b.indexOf(%s)>=0)+" url="+location.href;})()' % (memo,J(f"Voice Memo {memo} #Shorts"),J(vid.name)))
b=base64.b64encode(data).decode(); N=350000; parts=[b[i:i+N] for i in range(0,len(b),N)]
for i,p in enumerate(parts): (od/f"chunk{i}.js").write_text(("window.__vmb=[];" if i==0 else "")+f"window.__vmb.push('{p}');'c{i}'")
(od/"attach.js").write_text((y/"attach243.js").read_text().replace('"vm243_youtube_fresh.mp4"',J(vid.name)))
assert J(vid.name) in (od/"attach.js").read_text()
meta=dict(memo=memo,title=title,video=str(vid),bytes=len(data),sha256=sha,dur=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(vid)],capture_output=True,text=True).stdout),trimmed_from=rec["video_sha256"],photo_uuid=rec["photo_uuid"],date=date,chunks=len(parts),source_record=str(src/"Preparation record.json"))
(od/"meta.json").write_text(json.dumps(meta,ensure_ascii=False,indent=1)); print(json.dumps(meta,ensure_ascii=False))
