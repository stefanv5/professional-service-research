import sys,subprocess,re,html,urllib.parse,time,hashlib,io,os
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
qfile=sys.argv[1]
qs=[l.strip() for l in io.open(qfile,encoding="utf-8") if l.strip()]
for q in qs:
    fn="data/s360_"+hashlib.md5(q.encode()).hexdigest()[:8]+".html"
    url="https://www.so.com/s?q="+urllib.parse.quote(q)
    for attempt in range(4):
        subprocess.run(["curl","-sSL","-m","40","-A","Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36","-H","Accept-Language: zh-CN,zh;q=0.9","-H","Referer: https://www.so.com/",url,"-o",fn])
        if os.path.getsize(fn)>50000: break
        time.sleep(4)
    raw=open(fn,'rb').read()
    try: t=raw.decode('gb18030')
    except: t=raw.decode('utf-8','ignore')
    items=re.findall(r'<li class="res-list"(.*?)</li>',t,re.S)
    print("="*12,"Q:",q,"items:",len(items))
    for it in items[:7]:
        m=re.search(r'<h3[^>]*class="res-title"[^>]*>\s*<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>',it,re.S)
        if not m:
            m=re.search(r'<h3[^>]*>\s*<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>',it,re.S)
        if not m: continue
        title=html.unescape(re.sub('<[^>]+>','',m.group(2))).strip()
        md=re.search(r'data-mdurl="([^"]+)"',it)
        summ=re.search(r'class="res-list-summary"[^>]*>(.*?)</span>',it,re.S)
        s=html.unescape(re.sub('<[^>]+>','',summ.group(1))) if summ else ''
        date=re.search(r'class="g-c-gray">(.*?)</span>',it,re.S)
        print("*",title[:140])
        print("  U:",html.unescape(md.group(1))[:220] if md else m.group(1)[:220])
        print("  D:",re.sub('<[^>]+>','',date.group(1)).strip() if date else '')
        print("  S:",re.sub(r'\s+',' ',s)[:400])
    time.sleep(1.5)
