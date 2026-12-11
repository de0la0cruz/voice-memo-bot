# sprep.py memo -> spotify<memo>/ : pack video re-encoded so video==audio length (audio stream copied), title/desc, chunks, scripts
import sys,json,csv,hashlib,base64,html,subprocess,re
from pathlib import Path
memo=int(sys.argv[1]); H=Path.home(); od=H/f"tmp/vm-posts/gbotv1-podcast-20261210/spotify{memo}"; od.mkdir(exist_ok=True); assert not (od/"meta.json").exists()
pack=H/f"tmp/vm-posts/pack-more/batch/pos{memo:03d}/vm{memo}.mp4"
out=od/f"vm{memo}_spotify.mp4"
if not out.exists(): subprocess.run(["ffmpeg","-nostdin","-v","error","-n","-i",str(pack),"-map","0:v:0","-map","0:a:0","-c:v","libx264","-preset","medium","-crf","24","-c:a","copy","-shortest","-movflags","+faststart",str(out)],check=True)
def sd(t): return float(subprocess.run(["ffprobe","-v","error","-select_streams",t,"-show_entries","stream=duration","-of","csv=p=0",str(out)],capture_output=True,text=True).stdout.strip().strip(",").split(",")[0])
vd,ad=sd("v:0"),sd("a:0"); assert ad-vd<1.0 and vd-ad<1.0,(vd,ad)
row=[r for r in csv.DictReader(open(H/"Desktop/voice-memo-bot/data/ARCHIVE_CATALOG.csv")) if r['position']==str(memo)][0]
title=f"{row['title']} — Voice Memo {memo}"; assert len(title)<=200
xt=(H/f"tmp/vm-posts/pack-more/batch/pos{memo:03d}/x.txt").read_text().strip()
date=re.findall(r"Voice memo, [A-Z][a-z]+ \d+, \d{4}\.", xt)[-1]
paras=xt.split("\n\n"); h=''.join('<p>'+html.escape(p,quote=False)+'</p>' for p in paras)
if len(h)>3900:
    body=xt[:-len(date)].strip(); cut=body[:3500].rsplit(" ",1)[0].rstrip(" ,;:.")+" et cetera"
    h='<p>'+html.escape(cut,quote=False)+'</p><p>'+html.escape(date,quote=False)+'</p>'
J=json.dumps
(od/"title.txt").write_text(title+"\n"); (od/"desc.html").write_text(h+"\n")
data=out.read_bytes(); b=base64.b64encode(data).decode(); N=350000; parts=[b[i:i+N] for i in range(0,len(b),N)]
for i,p in enumerate(parts): (od/f"chunk{i}.js").write_text(("window.__vmb=[];" if i==0 else "")+f"window.__vmb.push('{p}');'c{i}'")
(od/"attach.js").write_text("""(function(){var b=atob(window.__vmb.join(''));var u=new Uint8Array(b.length);for(var i=0;i<b.length;i++)u[i]=b.charCodeAt(i);
var f=new File([u],%s,{type:'video/mp4',lastModified:Date.now()});var inp=Array.from(document.querySelectorAll('input[type=file]')).find(x=>(x.accept||'').indexOf('.mp4')>=0);
if(!inp) return 'no file input';var dt=new DataTransfer();dt.items.add(f);inp.files=dt.files;inp.dispatchEvent(new Event('change',{bubbles:true}));return 'size='+f.size+' url='+location.href;})()""" % J(out.name))
(od/"fill.js").write_text("""(function(){try{var title=%s,h=%s;var ti=document.getElementById('title-input');if(!ti)return 'no title input';
var set=Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set;ti.focus();set.call(ti,title);ti.dispatchEvent(new Event('input',{bubbles:true}));ti.blur();
var ta=document.querySelector('textarea[name=description]');if(!ta){var cb=document.querySelector('input[type=checkbox]');cb.click();ta=document.querySelector('textarea[name=description]');}
if(!ta)return 'no textarea';var s2=Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype,'value').set;ta.focus();s2.call(ta,h);ta.dispatchEvent(new Event('input',{bubbles:true}));ta.dispatchEvent(new Event('change',{bubbles:true}));ta.blur();
var ex=document.querySelector('input[name=podcastEpisodeIsExplicit]');if(ex&&!ex.checked)ex.click();var fu=document.getElementById('full-episode');if(fu&&!fu.checked)fu.click();
return 'title='+(ti.value===title)+' desc='+(ta.value===h)+' explicit='+(ex&&ex.checked)+' full='+(fu&&fu.checked);}catch(e){return 'ERR '+e;}})()""" % (J(title),J(h)))
(od/"has.js").write_text("(function(){var b=document.body.innerText||'';return 'has=%d:'+(b.indexOf(%s)>=0)+' url='+location.href;})()" % (memo,J(f"Voice Memo {memo}\n")))
sha=hashlib.sha256(data).hexdigest()
(od/"meta.json").write_text(json.dumps(dict(memo=memo,title=title,video=str(out),bytes=len(data),sha256=sha,video_s=vd,audio_s=ad,source_pack=str(pack),photo_uuid=None,chunks=len(parts),desc_html_len=len(h)),ensure_ascii=False,indent=1))
print(memo,title,len(parts),round(vd,2),round(ad,2),len(h))
