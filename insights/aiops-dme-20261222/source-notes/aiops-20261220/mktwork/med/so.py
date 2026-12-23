import sys, re, html, subprocess, urllib.parse, os
base=os.path.dirname(os.path.abspath(__file__))
out=[]
for q in sys.argv[1:]:
    url="https://www.so.com/s?q="+urllib.parse.quote(q)+"&pn=1"
    fn=os.path.join(base,"so.html")
    subprocess.run(["curl","-sL","--max-time","30","-A","Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36",url,"-o",fn])
    s=open(fn,encoding="utf-8",errors="ignore").read()
    blocks=re.findall(r'<li class="res-list".*?</li>',s,re.S)
    out.append("### Q: "+q+f"  blocks={len(blocks)}")
    for b in blocks[:12]:
        m=re.search(r'<h3[^>]*>.*?<a[^>]*href="([^"]+)"[^>]*>(.*?)</a>',b,re.S)
        if not m: continue
        t=html.unescape(re.sub(r'<[^>]+>','',m.group(2)))
        u=html.unescape(m.group(1))
        if 'so.com/link' in u:
            mm=re.search(r'data-res=\'\{[^\']*"url":"([^"]+)"',b)
        sm=re.search(r'class="res-list-summary"[^>]*>(.*?)</span>',b,re.S) or re.search(r'<p[^>]*>(.*?)</p>',b,re.S)
        sn=html.unescape(re.sub(r'<[^>]+>','',sm.group(1))) if sm else ''
        out.append(t+"\n"+u+"\n"+sn[:400]+"\n-")
    out.append("")
open(os.path.join(base,"sores.txt"),"w",encoding="utf-8").write("\n".join(out))
print("ok")
