id=$1
curl -s "https://www.youtube.com/oembed?url=https://www.youtube.com/shorts/$id&format=json" | python3 -c "import sys,json;d=json.load(sys.stdin);print('oembed',d['title'],'|',d['author_name'],d['author_url'],d.get('width'),d.get('height'))"
curl -s -A "Mozilla/5.0" "https://www.youtube.com/shorts/$id" -o /tmp/gbv1s.html -w 'shorts_http=%{http_code} final=%{url_effective}\n'
python3 -c "
import re;t=open('/tmp/gbv1s.html',errors='ignore').read()
print('play',re.findall(r'\"playabilityStatus\":\{\"status\":\"(\w+)',t)[:1],'len',re.findall(r'\"lengthSeconds\":\"(\d+)',t)[:1],'private',re.findall(r'\"isPrivate\":(\w+)',t)[:1],'unlisted',re.findall(r'\"isUnlisted\":(\w+)',t)[:1],'canonical',re.findall(r'<link rel=\"canonical\" href=\"([^\"]+)',t)[:1])"
