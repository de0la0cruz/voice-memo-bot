#!/bin/bash
# shortpost.sh MEMO : own new tab, refuse if Short already on channel, upload Short, fill, Public, Publish (never Verify)
M=$1; D=~/tmp/vm-posts/gbotv1-podcast-20261210/short$M; cd $D || exit 1; A=~/tmp/vm-posts/gbotv1-20261210/activate.scpt
[ -e live.txt ] && { echo "live.txt exists - already done"; exit 9; }
pub=$(curl -s -A "Mozilla/5.0" "https://www.youtube.com/@Daidalos_Zeus/shorts" | grep -c "Voice Memo $M #Shorts"); [ "$pub" != "0" ] && { echo "PUBLIC SHORT EXISTS - skip"; exit 9; }
echo 'document.visibilityState' > vs.js
NCH=$(ls chunk*.js | wc -l | tr -d ' ')
T=$(bash ~/tmp/vm-posts/gbotv1-20261210/newtab.sh "https://studio.youtube.com/channel/UCu8m4hZOpTtpmazTa3WffRg/videos/upload"); echo $T > tab.txt; sleep 11
p(){ osascript $A $T >/dev/null; osascript peek.scpt "$D/$1" $T 2>/dev/null; }
echo "vis=$(p vs.js)"; h=$(p has.js); echo "$h" | cut -c1-60
echo "$h" | grep -q "has=$M:true" && { echo "ALREADY ON CHANNEL - skip"; exit 9; }
echo "$h" | grep -q "rawname=true" && { echo "DRAFT EXISTS - stop for review"; exit 8; }
echo "$h" | grep -q "studio.youtube.com" || { echo "NOT ON STUDIO (sign-in?)"; exit 7; }
p create.js | head -1; sleep 2; p clickupload.js | cut -c1-20; sleep 3
for i in $(seq 0 $((NCH-1))); do r=$(osascript peek.scpt $D/chunk$i.js $T 2>/dev/null); [ "$r" = "c$i" ] || { echo "chunk $i -> $r"; exit 2; }; done
p url.js | grep -q studio.youtube.com || { echo URL CHANGED; exit 2; }
p attach.js; sleep 20
p probefocus.js | cut -c1-40
for k in 1 2 3; do p fill.js >/dev/null; sleep 2; c=$(p ytcheck.js); echo "$c" | grep -q "titleCount=1" && echo "$c" | grep -q "start=1 date=1" && break; sleep 5; done
echo "$c"; echo "$c" | grep -q "titleCount=1" && echo "$c" | grep -q "start=1 date=1" || { echo FILL FAIL; exit 3; }
fn=$(p ytdlg.js | grep -A1 '^Filename' | tail -1); echo "file=$fn"; [ -z "$fn" ] || [ "$fn" = "vm${M}_short.mp4" ] || { echo FILENAME MISMATCH; exit 3; }
for i in 1 2 3; do p next.js >/dev/null; sleep 3; done
p public.js; sleep 2; p ytdlg.js | grep -q "Public checked=true" || { echo PUBLIC FAIL; exit 4; }
p publish.js; sleep 5; p anywaystate.js | head -1; p anyway.js; sleep 8
pub=$(p vis.js | grep -o "Video published[^|]\{0,200\}" | head -1); echo "$pub"
echo "$pub" | grep -o 'https://youtu[^ ]*' | head -1 > live.txt; cat live.txt
