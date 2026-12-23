import sys,subprocess,re,html,urllib.parse,time,hashlib,io,os
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
qfile=sys.argv[1]
qs=[l.strip() for l in io.open(qfile,encoding="utf-8") if l.strip()]
for q in qs:
    fn="data/bd_"+hashlib.md5(q.encode()).hexdigest()[:8]+".html"
    url="https://www.baidu.com/s?wd="+urllib.parse.quote(q)+"&rn=20"
    subprocess.run(["curl","-sS","-m","40","-A","Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36","-H","Accept-Language: zh-CN,zh;q=0.9",url,"-o",fn])
    t=open(fn,encoding='utf-8',errors='ignore').read()
    blocks=re.split(r'<div[^>]*class="result[^"]*"',t)[1:]
    print("="*12,"Q:",q,"blocks:",len(blocks))
    n=0
    for b in blocks:
        m=re.search(r'<h3[^>]*>\s*<a[^>]*>(.*?)</a>',b,re.S)
        if not m: continue
        title=html.unescape(re.sub('<[^>]+>','',m.group(1))).strip()
        mu=re.search(r'mu="([^"]+)"',b)
        txt=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',b)))
        txt=re.sub(r'(srcid|tpl|m-name|m-path|data-cost|data-click|data-op)[^>]*','',txt)
        print("*",title[:130])
        print("  U:",html.unescape(mu.group(1))[:200] if mu else "?")
        print("  S:",txt[:420])
        n+=1
        if n>=6: break
    time.sleep(2)
