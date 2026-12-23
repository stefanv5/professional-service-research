## IDC 的三类证据，分别回答需求、市场与采购

**先确定最费时的工作。** [《From Legacy NOC to Modern Operations Center》](https://www.wisdominterface.com/wp-content/uploads/2025/09/report-idc-from-legacy-noc-to-modern-operations-center-1.pdf)（2024 年 8 月，PagerDuty 赞助，图 1）询问实施 AIOps 时最重要的两项能力。根因分析占 29.8%，主动预测和趋势分析占 28.8%，事件响应流程自动化占 25%。原始调查在 2023 年 10 月进行，104 人、多选、未加权。这是需求信号，不能当作当前部署率。立项时应先计算本企业的定界、等待审批和恢复各耗时多久。

**核清市场统计边界。** [《2024 年中国 IT 智能运维软件产品市场报告》官方摘要](https://www.idc.com/resource-center/press-releases/idc%EF%BC%9Ait%E6%99%BA%E8%83%BD%E8%BF%90%E7%BB%B4%E8%BD%AF%E4%BB%B6%EF%BC%9A%E4%B9%98%E6%95%B0%E6%99%BA%E5%8C%96%E6%B5%AA%E6%BD%AE%EF%BC%8C%E5%BC%80%E8%BE%9F%E6%99%BA%E8%83%BD%E8%BF%90%E7%BB%B4/)（2025 年 6 月 9 日）公布软件规模 34.1 亿元，新增一体化运维平台约 7.9 亿元，其余三类约 26.2 亿元。同比增长 2.8% 仅适用于剔除新增类别的口径。报告强调金融更关心体验与风险，大型制造企业面临设备互联和信息技术与生产技术融合难题。估算专业服务需求时应按跨域接口、场景数和服务期限单独测算，不能套用软件市场规模。

**把业务影响与执行权分开验。** [《Worldwide AIOps 2026 Vendor Assessment》](https://newrelic.com/sites/default/files/2026-03/New_Relic_IDC_MarketScape_AIOps1.pdf)（2026 年 3 月，US54116226，New Relic 托管节选）建议先分析告警或变更压力，再追溯客户获得服务的方式。节选讨论如何关联业务旅程与交易成本，也提醒买方检查职责分离、变更后验证和自动化级联限制。后者针对所评产品，不能推广为所有平台的缺陷。建议分开演示受损对象识别和越权动作拦截。

## 埃森哲的技术方案如何连接业务、运维与 AI

**用服务地图判断业务影响。** [《Accenture & Dynatrace》](https://www.accenture.com/content/dam/accenture/final/accenture-com/document/Dynatrace.pdf)（2025 年，罗马云创新中心方案）描述在 OpenShift 中持续发现容器和应用依赖，用 AI 辅助根因分析。ServiceNow 使用 Dynatrace 数据，将基础设施关联到业务服务，形成服务地图和影响树。专业服务要补齐企业自己的业务目录、服务责任人、映射更新规则。验收时随机选一次已知故障，检查影响树能否找全受损业务并排除正常业务。

**让预测结果进入处理流程。** [《Accenture & Splunk》](https://www.accenture.com/content/dam/accenture/final/accenture-com/document/Splunk.pdf)（2025 年，同一中心的另一项方案）将混合云日志、指标和调用追踪集中分析，以机器学习预测故障，并结合服务管理和自动化工具分派修复工作。实施时要定义预测提前量、误报成本以及哪些预警只生成排查任务。两份方案可说明技术组合，均未提供有对照组的业务损失改善数据，也不代表同一客户实际采用了全部组件。

**把事件分析接到值班人员。** [《ServiceNow Knowledge 2026》](https://www.accenture.com/en/about/events/knowledge-servicenow)（2026 年 5 月 5 至 7 日，服务展示）介绍全栈可观测性、AI 事件运营与智能服务台的组合，覆盖一线分类、工单记录和员工通知。交付应明确一线可解决范围、转专家条件和用户回访方式。工单处理提速若伴随重开率升高，需回看是否过早关闭。活动材料未证明具体客户已实现这些收益。

## 埃森哲的研究与投资如何影响专业服务设计

**谁能做决定。** [《Rethinking IT operating models for the modern enterprise》](https://www.accenture.com/content/dam/accenture/final/accenture-com/document-3/Rethinking-IT-Operating-Models-Accenture-2025.pdf)（2025 年，第 7 页）讨论 CIO 团队制定治理与安全标准、业务部门承接部分技术职责的组织模式。延伸到 AIOps，可让业务方批准降级条件，平台团队落实最小权限，值班人员负责例外接管。该研究讨论组织分工，不能用于推算故障恢复收益。

**怎样控制自动处置。** [《AI innovation is nonstop. Your cloud foundation should be too.》](https://www.accenture.com/content/dam/accenture/final/accenture-com/document-fy26/q3/Accenture-AI-Ready-Cloud-Foundation.pdf)（2026 年，第 24、32 页）提出将实时健康信号、早期异常识别和自动修复结合，同时保留人的主导权。底层调查来自 216 名直接服务客户的埃森哲内部云转型人员。项目可先只读观察，再逐步开放可逆动作，独立验证业务结果后扩权。样本不代表五行业自治率。

**哪些能力必须行业化。** [埃森哲收购 Avanseus 网络 AI 技术公告](https://newsroom.accenture.com/news/2026/accenture-acquires-advanced-ai-technology-to-help-communications-companies-accelerate-autonomous-network-journeys)（2026 年 2 月 24 日）涉及网络规划、异常检测、预测与优化模型。它表明服务商在补强网络领域能力，未披露客户生产成效。可复用的是数据接入、工单编排和审计框架。换到不同网络域仍需重做拓扑校验、策略参数及业务影响测试。

**专业服务的意义。** 软件能发现技术关系，企业仍需有人把这些关系解释成业务损害，把处理建议转为有授权、有回退条件的操作，再用业务记录核实结果。客户若已具备这些能力，只需采购缺失环节。验收可让客户团队独立复演一场未知故障，确认交付后仍能更新映射、修订预案并追责。以上服务建议为本报告综合判断。
