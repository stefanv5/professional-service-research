import sys,re,html,subprocess,urllib.parse
import sys as _s; _s.stdout.reconfigure(encoding="utf-8", errors="replace")
q=sys.argv[1]
out=sys.argv[2]
url="https://cn.bing.com/search?q="+urllib.parse.quote(q)+"&count=20"
subprocess.run(["curl","-sS","-m","40","-A","Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36","-H","Accept-Language: zh-CN,zh;q=0.9",url,"-o",out],check=True)
t=open(out,encoding='utf-8',errors='ignore').read()
items=re.findall(r'<li class="b_algo".*?</li>',t,re.S)
print("results:",len(items))
for it in items:
    m=re.search(r'<h2[^>]*>\s*<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>',it,re.S)
    if not m: continue
    title=html.unescape(re.sub('<[^>]+>','',m.group(2))).strip()
    body=html.unescape(re.sub('<[^>]+>',' ',it))
    body=re.sub(r'\s+',' ',body)
    print("*",title[:150])
    print("  U:",m.group(1)[:200])
    print("  S:",body[:260])
