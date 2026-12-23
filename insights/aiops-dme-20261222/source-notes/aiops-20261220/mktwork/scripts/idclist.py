import sys,subprocess,json,urllib.parse
sys.stdout.reconfigure(encoding="utf-8",errors="replace")
after=sys.argv[1]
page=1
allr=[]
while True:
    url="https://www.idc.com/wp-json/wp/v2/press-release?after="+after+"T00:00:00&per_page=100&page="+str(page)+"&_fields=date,link,title"
    r=subprocess.run(["curl","-sSL","-m","90","-A","Mozilla/5.0",url],capture_output=True)
    try: d=json.loads(r.stdout.decode('utf-8'))
    except Exception as e: print("ERR",e); break
    if not isinstance(d,list) or not d: break
    allr+=d
    if len(d)<100: break
    page+=1
print("total",len(allr))
for x in allr:
    print(x['date'][:10], x['title']['rendered'].replace('&#038;','&').replace('&#8217;',"'")[:120])
