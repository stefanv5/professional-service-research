## 存储厂商卖什么，客户还要补什么

**工具与维保**　[NetApp Digital Advisor（2026）](https://docs.netapp.com/us-en/ontap/performance-admin/active-iq-digital-advisor-view-performance-concept.html)依赖 ONTAP 上报 AutoSupport 遥测，展示延迟、IOPS、负载效率和容量趋势。[技术支持范围](https://kb.netapp.com/on-prem/ontap/Perf/Perf-KBs/Does_the_NetApp_Technical_Support_Center_deliver_ONTAP_performance_health_checks_or_evaluations)明确排除主动性能体检。设备发生故障可按维保约定报修，要求证明核心交易高峰还有多少性能余量则需另行约定。

**增购主动支持**　[NetApp Support Account Manager](https://www.netapp.com/ko/media/8063-ds-support-account-manager.pdf)要求先有 SupportEdge 合同。共享服务人员按月跟踪最佳实践，分析工单趋势、容量和效率，按季度规划升级。升级建议与代客户执行升级要分别确认。

**优化咨询**　[Dell Optimize for Storage 服务说明，表 2–3](https://i.dell.com/sites/csdocuments/Legal_Docs/en/us/dell-emc-optimize-for-storage-sd-en.pdf)先建立架构图和性能容量基线，按所购档次逐月或逐季复核容量、日志和切换计划。实际切换测试需另约。该版日期为 2020 年，仅作采购条款参考，不能据此认定当前在售。

**持续托管**　[Hitachi Vantara STaaS（2026）](https://www.hitachivantara.com/en-us/pdf/solution-profile/storage-as-a-service-solution-profile.pdf)支持从按量订阅到全托管的选择，VSP 360 展示用量、成本与服务等级。需核对具体托管责任和指标层级。阵列服务承诺不能直接替代应用恢复承诺。

## 如何交付一次可验收的存储 AIOps 专业服务

**服务价值**　以银行月末批处理拖慢在线转账为假设场景。共享资源出现延迟时，存储团队只能直接看到部分路径。客户需要查清哪些交易受损、哪个负载可以调整、调整后批处理能否按时结束。以下为建议交付范围，非上述厂商的合同承诺。

**第一步　建立映射。** 应用负责人提供脱敏交易追踪和批作业时间窗。集成团队按事件时间对齐数据库等待、主机多路径、交换机端口、卷与存储池指标，记录卷迁移历史。交付可双向查询的依赖图和缺失字段清单，用已知交易与历史故障反查验证。

**第二步　验证诊断。** 用数据库锁等待、链路拥塞、共享池争用三类事故盲测。要求模型给出支持与反驳证据，缺少主机或网络遥测时允许拒答。比较仅用阵列告警和加入跨层证据后的首次正确定界时间、错派率及受损业务查全率。

**第三步　控制变更。** 若证据支持共享池争用，由业务负责人批准错开批次或限制作业负载。先小范围验证，保留撤销步骤。同步检查转账尾延迟、未决笔数和批处理完成时间。在线业务变快却错过清算窗口，不予验收。

**第四步　持续维护。** 首期按依赖图、盲测与演练分段验收。后续按覆盖应用和服务时段购买运营服务，每月抽查映射漂移、误诊和处置效果。客户具备自维能力时，移交规则、样本及更新手册即可。
