import sys,subprocess,json,urllib.parse
sys.stdout.reconfigure(encoding="utf-8",errors="replace")
kw=sys.argv[1]
url="https://www.idc.com/wp-json/wp/v2/press-release?search="+urllib.parse.quote(kw)+"&per_page=10&_fields=date,link,title"
r=subprocess.run(["curl","-sSL","-m","60","-A","Mozilla/5.0",url],capture_output=True)
d=json.loads(r.stdout.decode('utf-8'))
for x in d:
    print(x['date'][:10], x['title']['rendered'][:90])
    print("  ",urllib.parse.unquote(x['link']))
