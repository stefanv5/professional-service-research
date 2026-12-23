## 存储性能与容量｜先定界，再决定是否扩容

**性能异常如何定位**　[Dell AIOps 技术说明，2026-01-29](https://infohub.delltechnologies.com/en-us/p/dell-aiops-assure-infrastructure-integrity-with-ease/)按星期和小时学习容量与性能的正常波动，结合基础设施与虚拟机拓扑分析影响和可能根因。系统还可根据光模块发射功率下降，识别存储区域网络（SAN）未来一周、一个月或一个季度的光器件失效风险。预测对象是组件，不能将其直接解释为应用将在某天中断。

**容量何时需要干预**　[NetApp Digital Advisor 规划组件，2025-10-31](https://docs.netapp.com/us-en/active-iq/concept_overview_planning.html)标记容量接近或超过 90% 的系统，也列出已过期和未来半年内到期的软硬件，支持提交增容或续期请求。这些是管理阈值与流程功能，不能计作模型准确率。

**如何评估替代方案**　[Pure1 产品说明，2025 版](https://www.purestorage.com/content/dam/pdf/en/datasheets/ds-intelligent-storage-management-pure1.pdf#page=2)的 Workload Planner 支持使用预置或自定义负载，模拟新增、放大、克隆和跨阵列迁移对性能及容量的影响，并提出升级建议。情景模拟与生产迁移需要分别验收。

**专业服务切入点**　遇到支付尾延迟升高，先还原事发时的数据库、主机、路径和卷映射，比较同阵列其他卷及同服务其他路径。若只在单条路径异常，先查链路。若多卷同时恶化，再验证资源争用。用真实高峰回放比较调整路径、错峰批处理、迁移和扩容的效果，业务方以支付成功率和第 99 百分位耗时复核。

## 存储风险与自动化｜预警、建单和恢复分开验收

**硬件风险提前识别**　[华为 DME IQ 产品页，2026-12-20 查阅](https://e.huawei.com/cn/products/storage/data-management/eservice)披露硬盘故障提前 14 天预测、性能趋势预测 2 个月、容量趋势预测 365 天。三个窗口分别对应不同任务。原厂主动支持与工单跟踪需绑定维保服务。公开页面没有按盘型披露漏报、误报和实际提前量分布，不能把窗口当成每次换盘的准备时间。

**自动告知与智能建单**　[NetApp ONTAP 事件说明，2024-05-20](https://docs.netapp.com/us-en/ontap-ems/callhome-dsk-events.html)说明配置启用后，盘故障可触发 AutoSupport 上报。这类事件通知与故障预测需区分。[Pure1 产品说明，2025 版](https://www.purestorage.com/content/dam/pdf/en/datasheets/ds-intelligent-storage-management-pure1.pdf)披露，Pure1 Meta 将阵列遥测与已知问题指纹库比对，匹配后可自动创建事件并通知支持团队。工单落地之后仍需确认责任人、备件与维护窗口。

**自动执行的前提**　[Dell AIOps 技术说明，2026-01-29](https://infohub.delltechnologies.com/en-us/p/dell-aiops-assure-infrastructure-integrity-with-ease/)列出配置风险与漏洞提示，并支持通过 API 对接工单、配置管理和自动化编排工具。客户能否自动修复取决于具体集成、设备支持与授权。

**专业服务切入点**　对换盘、链路维护、固件升级分别编制前置检查。操作前核实冗余、重建状态和保护副本，发现冲突转人工。操作后核对重建完成、路径恢复和业务读写结果。分开统计预测命中率、有效提前量、首次派单正确率及业务恢复时间，保留误换件和未恢复记录。
