import sys, re, html, subprocess, os, json
base=os.path.dirname(os.path.abspath(__file__))
urls=[l.strip() for l in open(sys.argv[1],encoding='utf-8') if l.strip().startswith('http')]
out=[]
for url in urls:
    fn=os.path.join(base,"p.html")
    r=subprocess.run(["curl","-sL","--max-time","40","-w","\n__FINAL__%{url_effective}","-A","Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36",url,"-o",fn],capture_output=True,text=True)
    s=open(fn,encoding="utf-8",errors="ignore").read()
    s=re.sub(r'<script.*?</script>','',s,flags=re.S|re.I)
    s=re.sub(r'<style.*?</style>','',s,flags=re.S|re.I)
    t=re.sub(r'<[^>]+>',' ',s); t=html.unescape(t); t=re.sub(r'\s+',' ',t)
    out.append("### URL "+url+"\nFINAL: "+ (r.stdout or '').strip().replace('\n__FINAL__','') +"\n"+t[:5000])
open(os.path.join(base,"pages2.txt"),"w",encoding="utf-8").write("\n\n".join(out))
print("ok",len(urls))
