import re,html,sys,os
base=os.path.dirname(os.path.abspath(__file__))
s=open(os.path.join(base,'page.html'),encoding='utf-8',errors='ignore').read()
s=re.sub(r'<script.*?</script>','',s,flags=re.S|re.I); s=re.sub(r'<style.*?</style>','',s,flags=re.S|re.I)
t=re.sub(r'<[^>]+>',' ',s); t=html.unescape(t); t=re.sub(r'\s+',' ',t)
i=t.find('首页 成功案例')
open(os.path.join(base,'case.txt'),'w',encoding='utf-8').write(t[i if i>=0 else 0:][:4500])
print('ok',i)
