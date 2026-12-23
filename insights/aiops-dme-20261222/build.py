# -*- coding: utf-8 -*-
from pathlib import Path
base = Path(__file__).parent
def r(name): return (base/name).read_text(encoding='utf-8')
parts = [
 'head.part.html','body-open.part.html','summary.part.html','matrix.part.html','arch.part.html',
 'market.part.html','customers.part.html','rivals.part.html','dme-cap.part.html','dme-services.part.html',
 'opportunity-open.part.html','opportunity-value.part.html','sources.part.html',
 'chartdata.part.html','chartlib.part.html','archdata.part.html','script.part.html'
]
s = ''.join(r(p) for p in parts)
s = s.replace('<!--MARKET_CHARTS-->', r('market-charts.part.html'))
out = base.parent/'storage-aiops-dme-professional-services-report.html'
out.write_text(s, encoding='utf-8')
print(out, len(s))
