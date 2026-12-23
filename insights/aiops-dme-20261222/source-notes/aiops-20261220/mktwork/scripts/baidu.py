import sys,re,html,io
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
t=open(sys.argv[1],encoding='utf-8',errors='ignore').read()
blocks=re.split(r'<div[^>]*class="result[^"]*"',t)[1:]
print("blocks:",len(blocks))
for b in blocks[:12]:
    m=re.search(r'<h3[^>]*>.*?<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>',b,re.S)
    if not m:
        m=re.search(r'<a[^>]*href="([^"]+)"[^>]*>([^<]{4,80})</a>',b,re.S)
        if not m: continue
    title=html.unescape(re.sub('<[^>]+>','',m.group(2))).strip()
    body=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',b)))
    print("*",title[:140]); print("  U:",m.group(1)[:150]); print("  S:",body[:400])
