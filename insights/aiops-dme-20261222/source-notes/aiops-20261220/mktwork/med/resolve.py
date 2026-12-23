import sys, re, subprocess, os
base=os.path.dirname(os.path.abspath(__file__))
src=sys.argv[1]
lines=[l.strip() for l in open(src,encoding='utf-8') if l.strip().startswith('http')]
out=[]
for i,u in enumerate(lines):
    if 'so.com/link' in u:
        r=subprocess.run(["curl","-sL","--max-time","25","-A","Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36","-w","\n__FINAL__%{url_effective}",u],capture_output=True,text=True)
        body=r.stdout or ''
        m=re.search(r'location\.replace\(["\']([^"\']+)', body)
        if m: out.append(f"{i}\t{m.group(1)}")
        else:
            f=re.search(r'__FINAL__(.*)',body)
            out.append(f"{i}\t"+(f.group(1).strip() if f else ''))
    else:
        out.append(f"{i}\t{u}")
open(os.path.join(base,"resolved.txt"),"w",encoding="utf-8").write("\n".join(out))
print("ok",len(lines))
