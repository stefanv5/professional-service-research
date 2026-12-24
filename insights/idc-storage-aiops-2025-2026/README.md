# IDC 存储智能运维研究索引（2025–2026）

检索截至 2026 年 12 月 24 日。只纳入近两年内能确认日期的 IDC 研究。以下均为报告链接与阅读笔记。厂商赞助已逐份列明。引用的是近两年研究中的产品分析或访谈结果，未采用其中转引的早年调查数字。

## 分析与 PDF 原文

[2024–2028 年 IDC 市场分析](../aiops-market-2024-2028/IDC-AIOps-2024-2028.md) · [Excel 年度测算](../aiops-market-2024-2028/AIOps-market-2024-2028.xlsx)

| 报告日期 | PDF 原文 | 重点页码 |
|---|---|---|
| 2025 年 6 月 | [HPE 与 AMD · 存储服务保障](./IDC-US53615225-HPE-SLAs.pdf) | 第 6 页，工作负载优化和服务保障 |
| 2025 年 11 月 | [HPE · 智能运维](./IDC-US53935525-HPE-AIOps.pdf) | 第 3–5 页，跨域诊断和智能配置 |
| 2026 年 3 月 | [NetApp · Data Infrastructure Insights](../storage-aiops-cases/01-idc.pdf) | 第 16 页，根因定位速度 |
| 2026 年 3 月 | [Infinidat · InfiniBox](./IDC-US54234026-Infinidat.pdf) | 第 20 页，支持来电与解决时间 |

## 最值得先读的三份

### 1. 跨域诊断与智能配置能做到什么

[IDC Spotlight · AIOps Brings Efficiency, Simplicity, and Productivity to IT Operations](https://www.hpe.com/psnow/downloadDoc/AIOps%20Brings%20Efficiency%2C%20Simplicity%2C%20and%20Productivity%20to%20IT%20Operations-a00155487enw.pdf?deepLink=&form=false&hf=regular&id=a00155487enw&isFutureVersion=true&originalObjectName=&prelaunchSection=&preview=false&print=&r=&section=&softrollSection=&ver=1#page=3)
2025 年 11 月，US53935525，Dave Pearson 撰写，HPE 赞助。产品分析，未公布一组客户的诊断准确率。

- 第 3 页讨论计算、网络和存储之间的依赖关系。第 4 页具体讲 HPE Alletra Storage MP B10000 如何关联虚拟化层与存储层异常，给出处置建议并自动发起支持请求。要区分通用技术框架和已描述的产品范围。
- 第 4 页还原配置下发过程。管理员选择工作负载、卷数、容量和主机，系统建议资源放置，并引导选择保护策略和服务质量。规划工具可以模拟新增负载对余量的影响。这与验证所有配置变更的影响范围、自动回滚仍有距离。
- 第 5 页明确指出混合厂商环境中的数据不完整、自动化权限不一致，以及审计和安全控制问题。可据此设计跨平台变更评估，但报告没有给出客户单独采购这项服务的金额。

### 2. 跨域定位带来多少客户收益

[IDC · The Business Value of NetApp Data Infrastructure Insights](https://assets.netapp.com/asset/f4d59a08-8f74-4301-aeea-a5eba80747f3/The-Business-Value-of-NetApp-Data-Infrastructure-Insights.pdf#page=16) · [厂商公开摘要](https://www.netapp.com/blog/it-infrastructure-with-ai-powered-observability/) · [仓库原文](../storage-aiops-cases/01-idc.pdf)
2026 年 3 月，US54271626-BVSB，NetApp 赞助。第 5–7、16 页。IDC 在 2025 年 12 月访谈了 4 家机构。

受访客户报告根因识别快了 49%。客户举例说明如何顺着服务器到存储的拓扑找到故障位置和 SAN 连接。平台同时提供机器学习异常识别、拓扑映射和统一视图。研究未分离各项贡献，也未报告根因命中率。若 DME 要证明“定位准”，需另外统计有复盘结论的故障中首项根因命中比例，并同时报告无法给出结论的比例。

### 3. 预测分析和主动支持如何衡量

[IDC · The Business Value of Infinidat InfiniBox Storage](https://www.infinidat.com/en/resource-pdfs/white-paper-idc-business-value-infinibox.pdf#page=20)
2026 年 3 月，US54234026-BVWP，Infinidat 赞助。第 8 页介绍 InfiniVerse 的遥测、预测分析、事件识别和主动支持建议。第 20 页表 5 给出 2025 年 12 月 8 家机构访谈对比。

| 指标 | 采用前 | 采用后 | IDC 报告的降幅 |
|---|---:|---:|---:|
| 每周支持来电次数 | 63.2 | 31.4 | 50% |
| 平均解决时长（小时） | 3.4 | 2.5 | 27% |

这些数字反映整套存储方案的变化，包括平台稳定性、自动优化和管理工具的贡献。无法由此得出智能预测单项收益或风险盘预测准确率。

## 补充研究

[IDC · SLAs Raise Expectations on Business Outcomes and Investment Protection for Storage Solutions](https://www.hpe.com/psnow/downloadDoc/SLAs%20Raise%20Expectations%20on%20Business%20Outcomes%20and%20Investment%20Protection%20for%20Storage%20Solutions-a00149992enw.pdf?contentDisposition=attachment&deepLink=&form=false&hf=regular&id=a00149992enw&isFutureVersion=true&isLinearized=false&originalObjectName=&prelaunchSection=&preview=false&print=&r=&section=&softrollSection=&ver=1#page=6)（2025 年 6 月，US53615225，HPE 与 AMD 赞助）。第 6 页将 AIOps 用于工作负载优化、加快资源下发与性能排障，列举潜在业务收益。适合研究哪些结果可以纳入服务验收，不能据此承诺具体收益。

[IDC · AI-Ready Data Storage Infrastructure Special Study: Worldwide Survey Read-Out of Findings](https://my.idc.com/getdoc.jsp?containerId=US53856625)（2025 年 10 月，US53856625）。[IDC 官方说明](https://www.idc.com/resource-center/blog/ai-ready-storage-and-adi/)披露调查覆盖超过 1,000 名相关架构师。[2026 年 5 月的市场概览及相关研究介绍](https://www.idc.com/resource-center/definitions/what-is-ai-ready-data-storage-infrastructure/)讨论自动数据管理、智能分析与合规。调查主要研究存储如何支撑 AI 工作负载，不用来估算存储智能运维采用率或市场规模。

## 对 DME 专业服务的判断

跨域诊断有小样本客户收益依据。智能变更有产品能力和风险治理方面的依据，仍缺少对变更失败率、自动回滚成功率或单独服务采购的量化验证。若做首批项目，可分别记录从故障出现到确认根因的时长、根因首选命中率，以及同类配置变更的失败率和恢复耗时。上述指标属于建议，不能标成 IDC 研究结果。

本轮未找到 IDC 对全球或中国存储 AIOps 软件、专业服务分别统计的公开收入数据，也未找到可直接引用的近两年跨厂商存储 AIOps 专项采用率调查。
