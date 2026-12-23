import sys, re, html, subprocess, urllib.parse, os
base = os.path.dirname(os.path.abspath(__file__))
qs = sys.argv[1:]
outs=[]
for q in qs:
    url = "https://www.bing.com/search?q=" + urllib.parse.quote(q) + "&setlang=zh-cn&count=30"
    out = os.path.join(base, "last.html")
    subprocess.run(["curl","-sL","--max-time","30","-A","Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36","-H","Accept-Language: zh-CN,zh;q=0.9",url,"-o",out])
    s=open(out,encoding='utf-8',errors='ignore').read()
    items=re.findall(r'<li class="b_algo".*?</li>', s, re.S)
    outs.append("### QUERY: "+q+f"  (items={len(items)})")
    for it in items[:10]:
        m=re.search(r'<h2>.*?<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>', it, re.S)
        if not m: continue
        u, t = m.group(1), re.sub(r'<[^>]+>','',m.group(2))
        sn = re.search(r'<p[^>]*>(.*?)</p>', it, re.S)
        sn = re.sub(r'<[^>]+>','',sn.group(1)) if sn else ''
        outs.append(html.unescape(t).strip()+"\n"+u.strip()+"\n"+html.unescape(sn).strip()[:350]+"\n-")
open(os.path.join(base,"results.txt"),"w",encoding="utf-8").write("\n".join(outs))
print("ok")
