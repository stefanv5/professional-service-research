import sys,subprocess,re,html,hashlib
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
url=sys.argv[1]
fn="data/p_"+hashlib.md5(url.encode()).hexdigest()[:8]+".html"
subprocess.run(["curl","-sSL","-m","45","-A","Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36","-H","Accept-Language: zh-CN,zh;q=0.9",url,"-o",fn])
raw=open(fn,'rb').read()
enc='utf-8'
head=raw[:3000].lower()
if b'charset=gb' in head or b'charset="gb' in head: enc='gb18030'
t=raw.decode(enc,'ignore')
t=re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>',' ',t)
t=re.sub(r'(?s)<[^>]+>',' ',t)
t=html.unescape(t)
t=re.sub(r'[ \t\r\f\v]+',' ',t)
t=re.sub(r'\n\s*\n+','\n',t)
print("FILE:",fn,"BYTES:",len(raw))
print(t[int(sys.argv[3]) if len(sys.argv)>3 else 0:int(sys.argv[2]) if len(sys.argv)>2 else 6000])
