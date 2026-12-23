import sys,re,html
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
t=open(sys.argv[1],encoding='utf-8',errors='ignore').read()
items=re.findall(r'<li class="b_algo".*?</li>',t,re.S)
print("n=",len(items))
for it in items:
    m=re.search(r'<h2[^>]*>\s*<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>',it,re.S)
    if not m: continue
    title=html.unescape(re.sub('<[^>]+>','',m.group(2))).strip()
    body=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',it)))
    print("*",title[:140]); print("  U:",m.group(1)[:200]); print("  S:",body[:300])
