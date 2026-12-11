# podledger.py <memo> <slot youtube_short|youtube_podcast|spotify|apple> <url> <verify note> : append-only to vm-posting-audit.jsonl, VM-POSTING-AUDIT.md, podcast-upload-status.json; commit only these lines; push
import json,sys,datetime,subprocess as sp
from pathlib import Path
R=Path.home()/"Desktop/voice-memo-bot"; memo,slot,url,ver=int(sys.argv[1]),sys.argv[2],sys.argv[3],sys.argv[4]
D=Path.home()/f"tmp/vm-posts/gbotv1-podcast-20261210/{'short' if slot=='youtube_short' else slot}{memo}"
meta=json.load(open(D/"meta.v2.json" if (D/"meta.v2.json").exists() else D/"meta.json")); now=datetime.datetime.now(); et=now.strftime("%Y-%m-%d %I:%M %p ET")
plat={'youtube_short':'youtube_short','youtube_podcast':'youtube_podcast','spotify':'spotify_podcast','apple':'apple_podcasts'}[slot]
au={"ts_et":et,"event":"posted","memo":memo,"platform":plat,"url":url,"run_id":now.strftime("%Y%m%dT%H%M%S")+f"-vm{memo}-{plat}",
 "driver":"chrome_applescript_gbot","title":meta.get("title"),"note":"Edgar Dec 10 7:41 PM ET 'Video all three' podcast slot fill; live check: "+ver,
 "posted_from":"Mac Studio · adapter chrome_applescript_gbot · Edgar's Google Chrome Default profile (own tab)","video_path":meta["video"],"video_sha256":meta["sha256"],"video_bytes":meta["bytes"],"photo_uuid":meta.get("photo_uuid")}
line=json.dumps(au,ensure_ascii=False)
md=f"- {et} · memo {memo} · {plat} · {url} · posted from: {au['posted_from']} · video: {meta['video']}"
for path,l in (("data/vm-posting-audit.jsonl",line),("docs/VM-POSTING-AUDIT.md",md)):
    with open(R/path,"a") as f: f.write(l+"\n")
st=json.load(open(R/"data/podcast-upload-status.json"))
pk={'youtube_short':'youtube','youtube_podcast':'youtube','spotify':'spotify','apple':'apple'}[slot]
ent={"show":"Edgar's Life","platform":pk,"episode":memo,"format":"video/mp4"+(" (YouTube Short, 1080x1920)" if slot=='youtube_short' else ""),"uploaded_et":et,"url_or_id":url,"sha256":meta["sha256"],
 "go_reference":"Edgar in GbotV1 chat 2026-12-10 7:41 PM ET: 'Video all three'","memo":memo,"slot":slot,"live_check":ver}
st["shows"]["Edgar's Life"][pk]["uploads"].append(ent)
(R/"data/podcast-upload-status.json").write_text(json.dumps(st,ensure_ascii=False,indent=1)+"\n")
def g(*c,inp=None): return sp.run(["git",*c],cwd=R,input=inp,capture_output=True,text=True,check=True).stdout
assert g("diff","--cached","--name-only").strip()=="", "index not clean"
for path,l in (("data/vm-posting-audit.jsonl",line),("docs/VM-POSTING-AUDIT.md",md)):
    head=g("show","HEAD:"+path)
    if not head.endswith("\n"): head+="\n"
    blob=g("hash-object","-w","--stdin",inp=head+l+"\n").strip(); g("update-index","--cacheinfo",f"100644,{blob},{path}")
g("add","data/podcast-upload-status.json")
g("commit","-qm",f"podcast: memo {memo} {plat} posted {et} (append-only)")
print(g("log","--oneline","-1").strip())
r=sp.run(["git","push","-q","origin","HEAD"],cwd=R,capture_output=True,text=True); print("push rc",r.returncode,r.stderr[-300:])
