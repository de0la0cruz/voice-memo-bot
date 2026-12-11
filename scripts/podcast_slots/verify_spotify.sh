id=$1; memo=$2
curl -s -A "Mozilla/5.0" "https://open.spotify.com/embed/episode/$id" -o /tmp/gbv1sp_$id.html
f=/tmp/gbv1sp_$id.html
t=$(grep -c "Voice Memo $memo " $f); d=$(grep -o '"duration":[0-9]*' $f | head -1); v=$(grep -o '"hasVideo":true' $f | head -1); s=$(grep -c "Edgar&#x27;s Life\|Edgar's Life" $f)
echo "title_match=$t show=$s $d $v"
