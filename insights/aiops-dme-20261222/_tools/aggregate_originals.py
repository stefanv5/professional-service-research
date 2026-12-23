# -*- coding: utf-8 -*-
"""Aggregate competitor source manifests. Does not execute downloaded files."""
import csv, hashlib, os, glob, datetime
from pathlib import Path
root = Path(__file__).resolve().parents[1] / 'competitor-originals'
mds = root / '_manifests'
rows = []
seen = set()
for f in sorted(mds.glob('*.tsv')):
    try:
        with f.open(encoding='utf-8-sig', newline='') as fh:
            rd = csv.DictReader(fh, delimiter='\t')
            for r in rd:
                if not r: continue
                r['_manifest'] = f.name
                key = (r.get('vendor',''), r.get('file',''), r.get('url',''))
                if key in seen: continue
                seen.add(key)
                rows.append(r)
    except Exception as e:
        print('manifest read error', f, e)

def sha256(p):
    h = hashlib.sha256()
    with open(p,'rb') as fh:
        for b in iter(lambda: fh.read(1<<20), b''): h.update(b)
    return h.hexdigest()

def kind(p):
    try:
        b = p.read_bytes()[:2048]
    except Exception:
        return 'missing'
    if b.startswith(b'%PDF'): return 'pdf'
    if b.startswith(bytes([0x89])+b'PNG'): return 'png'
    if b.startswith(b'PK'): return 'docx/xlsx(zip)'
    low = b.lower()
    if b'<html' in low or b'<!doctype html' in low: return 'html'
    return 'other'

# verify files and fill actual stats
for r in rows:
    fn = (r.get('file') or '').strip()
    if fn:
        p = root / fn
        if not (p.exists() and p.is_file()):
            v = (r.get('vendor') or '').strip().lower()
            cand = root / v / fn
            if cand.exists() and cand.is_file():
                p = cand
                r['file'] = f"{v}/{fn}"
        if p.exists() and p.is_file():
            sz = p.stat().st_size
            r['bytes_actual'] = str(sz)
            r['sha256_actual'] = sha256(p)
            r['kind_actual'] = kind(p)
            r['exists'] = 'yes'
        else:
            r['bytes_actual']=''; r['sha256_actual']=''; r['kind_actual']=''; r['exists']='NO'
    else:
        r['bytes_actual']=''; r['sha256_actual']=''; r['kind_actual']=''; r['exists']=''

cols = ['vendor','group','title','doc_type','url','final_url','status','content_type','bytes','sha256','file','fetched_at','notes','_manifest','exists','bytes_actual','sha256_actual','kind_actual']
out = root / 'MANIFEST.tsv'
with out.open('w',encoding='utf-8',newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=cols, delimiter='\t', extrasaction='ignore')
    w.writeheader()
    for r in sorted(rows, key=lambda x:(x.get('vendor',''),x.get('file',''),x.get('url',''))):
        w.writerow(r)

# README
from collections import Counter, defaultdict
by_vendor = defaultdict(list)
for r in rows: by_vendor[r.get('vendor','')].append(r)
ok = [r for r in rows if r.get('exists')=='yes' and r.get('status','').upper()!='FAILED']
fail = [r for r in rows if not (r.get('exists')=='yes' and r.get('status','').upper()!='FAILED')]
lines = []
lines.append('# 友商 AIOps 原文归档目录\n')
lines.append(f'抓取日期：2026-12-22 ｜ 文件根目录：`insights/aiops-dme-20261222/competitor-originals/`\n')
lines.append(f'共 {len(rows)} 条来源记录，其中已落盘 {len(ok)} 条，失败/未落盘 {len(fail)} 条。\n')
lines.append('## 目录结构\n')
lines.append('- 按厂商分目录：`ibm/`、`accenture/`、`dell/`、`netapp/`、`pure/`、`hpe/`、`hitachi/`、`huawei/`、`kyndryl/`、`wipro/`、`cognizant/`、`dynatrace/`、`other-sis/`')
lines.append('- 原始清单：`_manifests/*.tsv`；合并清单：`MANIFEST.tsv`（列：vendor, title, doc_type, url, status, bytes, sha256, file, notes 等）')
lines.append('- 本 README 由脚本从清单自动汇总；下载文件未被执行。\n')
lines.append('## 各厂商文件数与状态\n')
lines.append('| 厂商 | 已落盘 | 失败/未落盘 | 文件类型 |')
lines.append('|---|---:|---:|---|')
for v in sorted(by_vendor):
    vs = by_vendor[v]; vok=[r for r in vs if r in ok]; vf=[r for r in vs if r in fail]
    types = Counter((r.get('kind_actual') or r.get('doc_type') or '?') for r in vok)
    lines.append(f"| {v} | {len(vok)} | {len(vf)} | {', '.join(f'{k}:{n}' for k,n in types.most_common()) or '-'} |")
lines.append('\n## 已落盘文件\n')
for v in sorted(by_vendor):
    lines.append(f'\n### {v}\n')
    for r in sorted([x for x in by_vendor[v] if x in ok], key=lambda x:x.get('file','')):
        lines.append(f"- `{r.get('file','')}` — {r.get('title','')}｜{r.get('doc_type','')}｜{r.get('bytes_actual','')} bytes｜{r.get('url','')}")
lines.append('\n## 失败 / 未落盘\n')
for r in sorted(fail, key=lambda x:(x.get('vendor',''),x.get('url',''))):
    lines.append(f"- {r.get('vendor','')}｜{r.get('url','')}｜{r.get('status','')}｜{r.get('notes','')}")
lines.append('\n## 使用提示\n')
lines.append('- `notes` 含 `local-cache` 表示来自本地缓存（非本次直连）；`reader` / `archive` 表示经 Jina Reader 或 Wayback 获取，内容为原文抽取/存档，不等于原始服务器响应。')
lines.append('- 直连成功的 HTML 为原始响应；PDF 已校验 `%PDF` 文件头。签约或引用前请以厂商最新官方页面为准。')
(root / 'README.md').write_text('\n'.join(lines)+'\n', encoding='utf-8')
print('records',len(rows),'ok',len(ok),'fail',len(fail),'->',out)
