import sys,subprocess,json,urllib.parse,io
sys.stdout.reconfigure(encoding="utf-8",errors="replace")
kw=sys.argv[1]
url="https://www.idc.com/wp-json/wp/v2/press-release?search="+urllib.parse.quote(kw)+"&per_page="+(sys.argv[2] if len(sys.argv)>2 else "30")+"&_fields=id,date,link,title"
r=subprocess.run(["curl","-sSL","-m","60","-A","Mozilla/5.0",url],capture_output=True)
try:
    d=json.loads(r.stdout.decode('utf-8'))
except Exception as e:
    print("ERR",e,r.stdout[:300]); sys.exit()
if isinstance(d,dict): print(d); sys.exit()
print("kw:",kw,"n:",len(d))
for x in d:
    t=x['title']['rendered'].replace('&amp;','&')
    print(x['date'][:10],t[:110])
    print("   ",urllib.parse.unquote(x['link'])[:170])
