import sys, re, html, subprocess, os
base=os.path.dirname(os.path.abspath(__file__))
out=[]
for url in sys.argv[1:]:
    fn=os.path.join(base,"page.html")
    subprocess.run(["curl","-sL","--max-time","40","-A","Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36",url,"-o",fn])
    s=open(fn,encoding="utf-8",errors="ignore").read()
    s=re.sub(r'<script.*?</script>','',s,flags=re.S|re.I)
    s=re.sub(r'<style.*?</style>','',s,flags=re.S|re.I)
    t=re.sub(r'<[^>]+>',' ',s); t=html.unescape(t); t=re.sub(r'\s+',' ',t)
    out.append("### URL "+url+"\n"+t[:6000])
open(os.path.join(base,"pages.txt"),"w",encoding="utf-8").write("\n\n".join(out))
print("ok")
