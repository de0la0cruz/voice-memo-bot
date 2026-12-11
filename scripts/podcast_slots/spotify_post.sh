#!/bin/bash
# spost.sh MEMO : own new tab -> Spotify wizard, upload, fill, Next, Publish now; prints creators episode id
ASSETS="$(cd "$(dirname "$0")/assets" && pwd)" || exit 7
M=$1; B=~/tmp/vm-posts/gbotv1-podcast-20261210; D=$B/spotify$M; cd "$D" || exit 1; A=~/tmp/vm-posts/gbotv1-20261210/activate.scpt
case "$M" in ''|*[!0-9]*) exit 2;; esac
sed "s/__MEMO__/$M/g" "$ASSETS/spotify_list.template.js" > "$D/has.js" || exit 7
[ -e live.txt ] && { echo "live.txt exists"; exit 9; }
grep -q "\"memo\": $M," ~/Desktop/voice-memo-bot/data/podcast-upload-status.json && python3 -c "
import json,sys;d=json.load(open('/Users/edgardelacruz/Desktop/voice-memo-bot/data/podcast-upload-status.json'));sys.exit(0 if any(u.get('memo')==$M for u in d['shows'][\"Edgar's Life\"]['spotify']['uploads']) else 1)" && { echo "ALREADY IN LEDGER"; exit 9; }
if [ -s eid.txt ]; then echo "Existing episode ID requires native verification"; exit 9; fi
if [ -s tab.txt ]; then
  T=$(cat tab.txt)
else
  T=$(bash ~/tmp/vm-posts/gbotv1-20261210/newtab.sh "https://creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episodes") || exit 7
  echo "$T" > tab.txt
fi
p(){ osascript $A "$T" >/dev/null; osascript $B/peek.scpt "$1" "$T" 2>/dev/null; }
h=''
for probe in {1..16}; do
  h=$(osascript "$B/peek.scpt" "$D/has.js" "$T" 2>/dev/null)
  case "$h" in *"has=$M:true"*) echo "ON LIST - skip"; exit 9;; *"has=$M:false"*"creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episodes"*) break;; esac
  if [ "$probe" = 2 ] || [ "$probe" = 9 ]; then
    osascript "$B/peek.scpt" "$ASSETS/sp_retry_list.js" "$T" 2>/dev/null
  fi
  sleep 4
done
echo "$h"
case "$h" in *"has=$M:false"*"creators.spotify.com/pod/show/0B5nj9Hxzdt25swEY6RskV/episodes"*) ;; *) echo "Episode list unavailable. No new episode created."; exit 7;; esac
new=$(p "$B/sp_new.js"); echo "$new"
case "$new" in *"/episode/wizard"*) ;; *) echo "New episode form unavailable"; exit 7;; esac
sleep 7
NCH=$(ls chunk*.js | wc -l | tr -d ' ')
for i in $(seq 0 $((NCH-1))); do r=$(osascript $B/peek.scpt $D/chunk$i.js $T 2>/dev/null); [ "$r" = "c$i" ] || { echo "chunk $i -> $r"; exit 2; }; done
p $D/attach.js; 
for k in $(seq 1 40); do sleep 6; u=$(p $B/href.js); echo "$u" | grep -q "/episode/[A-Za-z0-9]*/wizard" && p $B/sp_tail.js | grep -q "Preview ready" && break; done
echo "url=$u"; EID=$(echo "$u" | sed -n 's#.*/episode/\([A-Za-z0-9]*\)/wizard.*#\1#p'); [ -n "$EID" ] || { echo NO EPISODE ID; exit 3; }; echo $EID > eid.txt
p $B/sp_err.js | grep -q "can’t be published" && { echo "MEDIA ERROR"; p $B/sp_err.js | head -2; exit 4; }
f=$(p $D/fill.js); echo "$f"; sleep 3; fa=$(p $B/sp_alert.js); echo "$fa" | grep -q "podcastEpisodeIsExplicit=on" && echo "$fa" | grep -q "description=<p>" && echo "$fa" | grep -q "podcastEpisodeType=full" && echo "$f" | grep -q "title=true desc=true" || { echo FILL FAIL; echo "$fa"; exit 3; }
sleep 2; p $B/sp_next2.js; sleep 8
python3 - "$EID" <<'PYJS' || exit 5
import json,sys
from pathlib import Path
episode_id=sys.argv[1]
stage=Path("title.txt").read_text().strip()
path="/pod/show/0B5nj9Hxzdt25swEY6RskV/episode/"+episode_id+"/wizard"
check="""(() => {
 const text = document.body.innerText;
 const buttons = [...document.querySelectorAll('button')].filter(b =>
   b.getClientRects().length && !b.disabled && b.innerText.trim() === 'Publish');
 return location.pathname === PATH && text.includes(TITLE) &&
   text.includes('Review and publish') && buttons.length === 1 ? 'ready' : 'waiting';
})()"""
Path('check_review.js').write_text(check.replace('PATH',json.dumps(path)).replace('TITLE',json.dumps(stage)))
PYJS
for probe in {1..15}; do
  review=$(p "$D/check_review.js")
  [ "$review" = ready ] && break
  sleep 2
done
[ "$review" = ready ] || { echo "Existing draft requires review before publishing"; exit 5; }
r=$(p $B/sp_pub.js); echo "$r"; [ "$r" = "clicked publish" ] || exit 6
sleep 12
confirmed=$(p "$B/sp_state.js" | grep -o "Episode published![^/]*/[^/]*/[^/]*" | head -1)
[ -n "$confirmed" ] || { echo "Publication submitted; reconcile the existing episode ID"; exit 5; }
echo "$confirmed"
printf '%s\n' "$EID" > published.flag
echo "EID=$EID"
