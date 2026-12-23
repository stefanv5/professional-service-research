# QA Report — competitor-originals 补缺与巡检

> 终稿说明：QA 完成后，`other-sis/tcs-ignio.html` 与 `dell/dell-aiops-infohub.html` 已移入 `_excluded-captures/` 并在对应 manifest 中改为 FAILED；最终统计以重新生成的 `MANIFEST.tsv` 与 `README.md` 为准（78 条成功，含 HPE developer 2 条）。
日期：2026-12-22 ｜ 巡检根目录：`competitor-originals/`
补缺清单：`_manifests/gapfill.tsv`（13 列，格式与 `_manifests/*.tsv` 一致）

## 1. 总量概览

| 项 | 数值 |
|---|---:|
| `MANIFEST.tsv` 记录（补缺前） | 117 |
| 其中已落盘（status=OK/200/ok） | 78 |
| 其中 FAILED/未落盘 | 39 |
| 本次新增成功文件 | 2（均在 `hpe/`） |
| `_manifests/gapfill.tsv` 记录 | 36（2 成功 + 34 失败/探测） |
| 补缺后已落盘文件合计 | 80 |

补缺前的厂商分布与 `README.md` 一致：hpe 0、pure 0、dell 2、netapp 8、accenture 7；其余厂商 62。
`README.md` 与 `MANIFEST.tsv` 本次**未回写**，仍显示 78/39 的旧统计；新增内容以 `_manifests/gapfill.tsv` 为准。

## 2. 已落盘文件逐项校验（78 个原有 + 2 个新增）

校验方法：对 `MANIFEST.tsv` 中所有 `file` 非空的成功记录，重新计算字节数与 SHA-256；PDF 检查 `%PDF` 文件头及尾部 2KB 内 `%%EOF`；HTML 按页面声明 charset 解码提取 `<title>`，并检索 403/Incapsula/Cloudflare/Akamai 挑战页特征；PNG 检查魔数；扫描 0 字节与重复内容文件。

| 检查项 | 结果 |
|---|---|
| 文件存在性（成功记录） | 78/78 存在（另有 19 条 FAILED 记录 file 为 `-`，不涉及文件） |
| 字节数 `bytes` 与磁盘一致 | 78/78 一致 |
| SHA-256 与 `MANIFEST.tsv` 一致 | 78/78 一致 |
| `bytes_actual` / `sha256_actual` / `kind_actual` 列一致性 | 全部一致 |
| PDF `%PDF` 文件头 | 全部通过（含 4 个 accenture PDF、1 个 dell、4 个 hitachi、4 个 huawei、1 个 netapp） |
| PDF `%%EOF` 尾部标记 | 全部通过（首个版本脚本误报，为读取首 4KB 的实现缺陷，已修正为读尾部；6 个被误报的 PDF 实际末尾均为 `%%EOF`） |
| HTML `<title>` 存在 | 全部存在（huawei/tcs-ignio 为 GBK/俄文页面，按声明 charset 解码正常） |
| 403/Chrome 挑战页 | 未发现。Deloitte/Infosys/ServiceNow/NetApp 页面中出现 `akamai` 字样为 CDN 客户端脚本/`akamaihd.net` 资源引用，非挑战页（误报已排除） |
| 0 字节文件 | 无 |
| 重复内容（同 SHA-256） | 无 |
| 新增文件 | `hpe/hpe-developer-greenlake-cloud.html` 78996B、`hpe/hpe-developer-greenlake-x10000-api-blog.html` 136398B，均已校验标题与哈希 |
| 源清单与合并清单漂移 | `_manifests/*.tsv` 中所有成功行按 basename 均能在 `MANIFEST.tsv` 找到；无缺失（`hpe-hitachi.tsv`/`huawei.tsv` 的 file 列只写 basename，`MANIFEST.tsv` 带目录前缀，属命名约定差异） |

## 3. 需关注的异常（按严重度）

1. **HIGH — `other-sis/tcs-ignio.html` 内容与来源不符**：`MANIFEST.tsv` 标注为「TCS ignio (AIOps product site)」，URL 为 `https://www.ignio.com/`；实际页面 `<title>` 为俄文「Гороскопы от IGNIO. Гороскоп-2026 (Красная Огненная Лошадь)...」，正文是俄语占星/算命站点（IGNIO 占星）。`ignio.com`（TCS 的 AIOps 产品域）当前已不再提供 TCS ignio 内容。该文件不是有效的 TCS ignio 原文，建议重新定位 TCS ignio 的正确站点（如 `tcs.com/products/ignio` 等）后替换；本报告不改动原文件。
2. **HIGH — `dell/dell-aiops-infohub.html` 无正文**：440414B 文件实际是 Dell InfoHub 通用着陆页（`<title>InfoHub | Dell USA</title>`，`<h1>InfoHub</h1>`）。本次复测 `https://infohub.delltechnologies.com/en-us/p/dell-aiops-assure-infrastructure-integrity-with-ease/` 仍为 301 → `www.dell.com/en-us/infohub/articles/<slug>` → 302 → `/en-us/infohub` 通用页；未找到可用的文章 URL。该记录虽然 200、非挑战页，但不含 "Dell AIOps: Assure infrastructure integrity with ease" 正文，引用时不应作为该主题原文。
3. **MEDIUM — `netapp/netapp-activeiq-storage-report-cache.pdf`、`netapp/netapp-san-cache.png`**：两份来自本地缓存，`MANIFEST.tsv` notes 已注明未在本次重新抓取、来源未复核；PDF/PNG 文件结构校验正常，但来源 URL 不可考。
4. **MEDIUM — 两份 huawei docx（`huawei-imaster-dme-24.1.0-whitepaper.docx`、`huawei-imaster-dme-25.1.0-whitepaper.docx`）**：为 local 来源，未解析、未执行（符合任务约束）。
5. **LOW — `accenture/accenture-newsroom-2026-advanced-ai-acquisition.html` 仅 13732B**：为正常短新闻页（标题已验证），非挑战页，属预期体积偏小。
6. **LOW — `README.md`/`MANIFEST.tsv` 未纳入本次 gapfill**：README 仍写 78 已落盘/39 失败；新增 2 个 HPE 文件与 34 条失败/探测记录只在 `_manifests/gapfill.tsv`。

## 4. 各重点厂商补缺结果

### Pure Storage — 仍缺（0 个文件）
- `purestorage.com` / `www.purestorage.com` / `purestorage.com` / `docs.` / `support.` / `info.` / `blog.` 及 `/uk/` `/au/` `/jp/` 本地化路径全部 TCP 连接超时（约 21s，curl exit 28，0 字节）。
- `www.purestorage.com/content/dam/pdf/en/datasheets/ds-intelligent-storage-management-pure1.pdf`、`.../case-studies/cs-idt-telecom.pdf`、`/products/pure1.html`、`/products/evergreen.html`、`/services/professional-services.html` 复测均为 000。
- 搜索：Bing 可达（200）但 3 组查询均无 purestorage 结果；Baidu 无 purestorage PDF 镜像；360 返回反爬页；DuckDuckGo/Google 不可达。未发现 brandfolder/CDN/地区站镜像。

### HPE — 部分补齐（新增 2 个文件）
- 成功：`developer.hpe.com` 可达（200），已归档 HPE Developer Portal 的 GreenLake 平台页与 X10000 GreenLake API 技术博客（标题、哈希已校验）。
- 仍失败：`www.hpe.com`（含 `/psnow/doc/*.pdf`、`/psnow/doc/*.html`）持续 Imperva 403（775B）；`h20195.www2.hpe.com/v2/getpdf.aspx/...` 经 `psnow.ext.hpe.com` 最终 302 到 `www.hpe.com/psnow/doc/...` 后 403；`psnow.ext.hpe.com/doc/c06959027.pdf` 直接 403；`www.opsramp.com` 本次 403（此前 000 TLS reset）；`support.hpe.com`、`techlibrary.hpe.com` 仅返回 9.3–9.4KB JS 鉴权跳转壳（无 `<title>`、无正文）；`buy.hpe.com` 为 HPE Store 页面、`investors.hpe.com` 为 IR 页，未发现 InfoSight / OpsRamp / Storage Optimization / HPE Services 原文。
- 结论：HPE InfoSight、OpsRamp、GreenLake（www 原文）、HPE Services、Storage Optimization 仍缺；GreenLake 已有 developer.hpe.com 侧的两份材料。

### Dell — 仍缺
- CloudIQ / APEX / Services overview：复测均 403（400/407/411B）；Managed Services、ProConsult、ProDeploy 维持此前 403 结论。
- InfoHub：文章 URL 仍重定向到通用 InfoHub 着陆页，无正文；无可用替代 infohub 文章 URL。现有 `dell-aiops-infohub.html` 经确认确实无正文（见异常 2）。

### NetApp — 仍缺 2 项
- SAM datasheet：`www.netapp.com/media/8063-ds-support-account-manager.pdf`、`netapp.com/media/...`、ko/us 变体均 403；`docs.netapp.com` 可达但未发现该 datasheet 副本。
- Active IQ 产品页：`www.netapp.com/data-management/active-iq/` 及 `www.netapp.com/` 均 403。
- `docs.netapp.com/us-en/active-iq/` 可达（13381B），此前已归档 `netapp-activeiq-index.html`，未重复下载。

### Accenture — 仍缺《Reinventing Enterprise Operations》PDF
- 本次 90s 重试：下载 294912B（约 3–5 KB/s），`%PDF-1.7` 头正常但尾部无 `%%EOF`，判定截断并丢弃，未落盘。
- 服务器限速约 4–6 KB/s 且不支持 Range（对 Range 返回 200）；按此速率完整 6,891,383B 约需 23 分钟，即使 `--max-time 600` 也只能到约 3MB，仍会截断。未再保存残片。
- 其余 7 个 accenture 文件（4 PDF + 3 HTML）校验全部通过。

## 5. 建议

- 对 `tcs-ignio.html` 与 `dell-aiops-infohub.html` 两条记录，在引用前替换为真实原文或降级标注为「非目标正文」。
- 后续补缺可优先尝试：Pure Storage 换网络出口/非中国大陆节点；HPE/Dell/NetApp 通过 archive.org（当前网络不可达）或授权代理获取；Accenture 大 PDF 需断点续传代理或更高速率出口。
- 若需统一统计，运行归档汇总脚本把 `_manifests/gapfill.tsv` 合并进 `MANIFEST.tsv` 并重新生成 `README.md`（本次按要求未改动原厂商目录成功文件与既有清单）。
