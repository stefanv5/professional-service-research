import sys, json, subprocess, os
base=os.path.dirname(os.path.abspath(__file__))
out=[]
for kw in sys.argv[1:]:
    body=json.dumps({"language":"zh","site":"cn","keyword":kw},ensure_ascii=True)
    subprocess.run(["curl","-s","--max-time","30","-X","POST",
      "https://e.huawei.com/external/api/services/pep/services/api/dynamic/apiserver/searchdirectnew",
      "-H","Content-Type: application/json","-H","User-Agent: Mozilla/5.0",
      "-H","Referer: https://e.huawei.com/cn/","-d",body,"-o",os.path.join(base,"hws.json")])
    d=json.load(open(os.path.join(base,"hws.json"),encoding="utf-8"))
    out.append("### KW "+kw)
    for x in d.get("data",[]):
        for it in (x.get("data") or []):
            out.append(f'{it.get("itemTitle")}\n{it.get("itemUrl")}')
    out.append("")
open(os.path.join(base,"hwres.txt"),"w",encoding="utf-8").write("\n".join(out))
print("ok")
