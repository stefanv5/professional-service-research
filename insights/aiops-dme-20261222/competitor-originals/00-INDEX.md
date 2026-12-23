# 友商原文快速索引（2026-12-22）

> 完整清单、URL、sha256、失败原因见 `MANIFEST.tsv` 与 `README.md`；原始抓取记录见 `_manifests/*.tsv`。

## 有原文落盘的厂商

| 厂商 | 核心原文文件（相对本目录） | 说明 |
|---|---|---|
| **IBM** | `ibm/ibm-consulting-aiops-services.html`、`ibm/ibm-instana-observability.html`、`ibm/ibm-turbonomic.html`、`ibm/ibm-storage-insights.html`、`ibm/ibm-technology-lifecycle-services.html`、`ibm/ibm-storage-defender.html` | 6 个官方 HTML；核心是 IBM Consulting AIOps services 页面 |
| **Accenture** | `accenture/accenture-dynatrace-solution.pdf`、`accenture/accenture-splunk-solution.pdf`、`accenture/accenture-ai-ready-cloud-foundation.pdf`、`accenture/accenture-rethinking-it-operating-models.pdf`、`accenture/accenture-managed-services.html`、`accenture/accenture-knowledge-servicenow-2026.html`、`accenture/accenture-newsroom-2026-advanced-ai-acquisition.html` | 4 个 PDF + 3 个 HTML；《Reinventing Enterprise Operations》PDF 因源站限速未落盘（见失败清单） |
| **Dell** | `dell/dell-optimize-storage-sd.pdf` | Optimize for Storage 服务说明 PDF 为有效原文；InfoHub 通用落地页不含文章正文，已移入 `_excluded-captures/` 并标 FAILED |
| **NetApp** | `netapp/netapp-activeiq-index.html`、`netapp/netapp-activeiq-planning.html`、`netapp/netapp-aiqum-performance-checker.html`、`netapp/netapp-data-infra-insights-san-analyzer.html`、`netapp/netapp-ontap-aiq-performance.html`、`netapp/netapp-tsc-performance-health-kb.html`、`netapp/netapp-activeiq-storage-report-cache.pdf`、`netapp/netapp-san-cache.png` | 6 篇官方 docs/KB + 2 个本地缓存；SAM datasheet 站点 403，未落盘 |
| **Hitachi Vantara** | `hitachi/hitachi-ai-operations.html`、`hitachi/hitachi-ai-operations-management.html`、`hitachi/hitachi-services.html`、`hitachi/hitachi-services-operations-management.html`、`hitachi/hitachi-everflex-service-options.html`、`hitachi/hitachi-storage-as-a-service-solution-profile.pdf`、`hitachi/hitachi-vsp-360-clear-sight-solution-profile.pdf`、`hitachi/hitachi-vsp-360-ai-powered-anomaly-detection.pdf`、`hitachi/hitachi-vsp-360-unified-data-management.pdf` | 5 个 HTML + 4 个 PDF；VSP 360 AIOps / Clear Sight / SOM / EverFlex |
| **华为** | `huawei/huawei-dme-storage-product.html`、`huawei/huawei-dme-eservice-product.html`、`huawei/huawei-blog-2026-agenticops.html`、`huawei/huawei-news-2026-ai-data-infrastructure.html`、`huawei/huawei-hi-care-service.html`、`huawei/huawei-improvement-services.html`、`huawei/huawei-co-care-service.html`、`huawei/huawei-dme-datasheet-202603-cn.pdf`、`huawei/huawei-imaster-dme-25.1.0-whitepaper.docx`、`huawei/huawei-case-bank-of-communications.html` 等 | 25 个官方文件：DME / DME IQ / DataMaster / Hi-Care / 提升服务 / Co-Care / 案例 / 本地 Data Sheet 与白皮书 |
| **Kyndryl** | `kyndryl/kyndryl-modern-operations.html`、`kyndryl/kyndryl-bridge-agentic-ai-proactive-it-operations.html`、`kyndryl/kyndryl-aiops-dynatrace-partnership-2023.html`、`kyndryl/kyndryl-bridge-launch-2022.html` | 4 个官方 HTML；Bridge 无独立产品页，用 Modern Operations + 新闻页 |
| **Wipro** | `wipro/wipro-aiops-introduction.html`、`wipro/wipro-moogsoft-partnership-2019.html` | 2 个官方 HTML |
| **Cognizant** | `cognizant/cognizant-resilient-it-operations.html`、`cognizant/cognizant-neuro-ai-it-operations.html` | 2 个官方 HTML |
| **Dynatrace** | `dynatrace/dynatrace-professional-services.html`、`dynatrace/dynatrace-aiops-platform.html`、`dynatrace/dynatrace-td-bank-case-study.html` | 3 个官方 HTML |
| **Capgemini** | `other-sis/capgemini-ai-powered-it.html` | 官方 HTML |
| **Deloitte** | `other-sis/deloitte-ai-data-operations-management-services.html`、`other-sis/deloitte-ai-in-it-operations.html`、`other-sis/deloitte-dynatrace-alliance-observability.html` | 3 个官方 HTML |
| **BigPanda** | `other-sis/bigpanda-home.html` | 官方首页 HTML |
| **ServiceNow** | `other-sis/servicenow-it-operations-management.html`、`other-sis/servicenow-observability.html` | 2 个官方 HTML（旧 AIOps URL 已 404） |
| **TCS** | `other-sis/tcs-home.html` | TCS 首页；`ignio.com` 已变为无关占星站，`tcs-ignio.html` 已移入 `_excluded-captures/` 并标 FAILED |
| **Infosys** | `other-sis/infosys-services.html` | 官方服务页 |

## 尚未取得原文（已记录失败原因）

| 厂商 | 目标 | 原因 |
|---|---|---|
| **HPE** | InfoSight / OpsRamp / GreenLake（www 原文）/ Services / Storage Optimization | `www.hpe.com` 被 Imperva/Incapsula 拦截（403/挑战页）；`opsramp.com` 403/TLS 重置；archive/reader 不可达。已从可达的 `developer.hpe.com` 补到 2 份 GreenLake 页面（见 `hpe/`）；核心 InfoSight/OpsRamp 原文仍缺，失败记录见 `manifests`。 |
| **Pure Storage** | Pure1 datasheet、Pure1 产品页、PS、Evergreen、IDT 案例等 6 个 URL | `purestorage.com` 在本机连接超时（curl 000）；未落盘。 |
| **Dell** | CloudIQ、APEX、Managed Services、ProConsult/ProDeploy、Services overview 等 | `www.dell.com` 403；仅取得 Optimize for Storage PDF，产品/服务页未落盘。 |
| **NetApp** | SAM datasheet、Active IQ 产品页 | `www.netapp.com` 403；docs/KB 已取得。 |
| **Accenture** | 《Reinventing Enterprise Operations》PDF | 源站限速导致下载截断；未采用截断文件。 |
| **IBM** | AIOps Readiness / 服务说明 PDF | 未检索到可验证候选 URL；官网 AIOps services 页面已取得。 |
| **ServiceNow / Kyndryl** | 旧 AIOps 产品页 / 独立 Bridge 产品页 | 官方站点已 404；已用后继/替代页面归档。 |

## 使用注意

- `notes` 中标注 `local-cache` 的文件是从本地既有缓存复制，不是本次直连重新获取。
- `Dell` 的 `dell-aiops-infohub.html` 是 InfoHub 通用落地页，不含文章正文，已移至 `_excluded-captures/` 并标 FAILED；引用该文前需另行取证。
- HPE、Pure 核心原文缺失系网络侧拦截/不可达（HPE 仅拿到 `developer.hpe.com` 的 2 份 GreenLake 材料），并非没有官网原文；待网络可达环境可补抓。
