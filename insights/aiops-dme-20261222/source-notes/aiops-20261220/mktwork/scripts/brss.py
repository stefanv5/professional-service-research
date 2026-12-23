import sys,subprocess,re,html,urllib.parse,io,time,hashlib
sys.stdout.reconfigure(encoding="utf-8",errors="replace")
qfile=sys.argv[1]
qs=[l.strip() for l in io.open(qfile,encoding="utf-8") if l.strip()]
for q in qs:
    url="https://www.bing.com/search?q="+urllib.parse.quote(q)+"&format=rss&count=30"
    r=subprocess.run(["curl","-sSL","-m","40","-A","Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0 Safari/537.36",url],capture_output=True)
    t=r.stdout.decode('utf-8','ignore')
    items=re.findall(r'<item>(.*?)</item>',t,re.S)
    print("="*10,"Q:",q,"items:",len(items))
    for it in items[:10]:
        ti=re.search(r'<title>(.*?)</title>',it,re.S); li=re.search(r'<link>(.*?)</link>',it,re.S); de=re.search(r'<description>(.*?)</description>',it,re.S)
        print("*",html.unescape(ti.group(1))[:120] if ti else '')
        print("  U:",li.group(1)[:180] if li else '')
        print("  S:",html.unescape(de.group(1))[:250].replace('\n',' ') if de else '')
    time.sleep(1)
