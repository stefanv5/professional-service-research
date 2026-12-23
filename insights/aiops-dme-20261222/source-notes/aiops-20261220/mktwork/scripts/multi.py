import sys,subprocess,re,html,urllib.parse,time,hashlib,io
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
qfile=sys.argv[1]
qs=[l.strip() for l in io.open(qfile,encoding="utf-8") if l.strip()]
for q in qs:
    fn="data/s_"+hashlib.md5(q.encode()).hexdigest()[:8]+".html"
    url="https://cn.bing.com/search?q="+urllib.parse.quote(q)+"&count=20"
    subprocess.run(["curl","-sS","-m","40","-A","Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36","-H","Accept-Language: zh-CN,zh;q=0.9",url,"-o",fn])
    t=open(fn,encoding='utf-8',errors='ignore').read()
    items=re.findall(r'<li class="b_algo".*?</li>',t,re.S)
    print("="*10,"Q:",q,"results:",len(items))
    for it in items[:8]:
        m=re.search(r'<h2[^>]*>\s*<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>',it,re.S)
        if not m: continue
        title=html.unescape(re.sub('<[^>]+>','',m.group(2))).strip()
        body=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',it)))
        print("*",title[:130]); print("  U:",m.group(1)[:180]); print("  S:",body[:230])
    time.sleep(2)
