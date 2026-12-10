# 业界 AIOps 的生产实践、存储竞争格局与运维服务

[研究总览](README.md) · [十条行业业务流](industry-workflows.md) · [端到端实施与验收](delivery-and-validation.md)

## 1. 哪些做法已经跑起来

这里的成熟度以公开实施证据判断。具名项目披露了运行方式和结果，可证明该范围内的实践；产品说明书能证明功能与前置条件；试点数字只能用于相应试点。按 TOGAF 的差距分析，逐项追问当前做不到什么、增加了哪项能力、谁执行下一步、最后由谁确认结果。

| 生产实践及证据 | 过去怎么处理 | 现在从输入到动作怎样衔接 | 公开结果及其适用范围 |
|---|---|---|---|
| 土耳其 İşbank，华为存储主动支持 | 设备巡检、故障上报和专家介入需协调 | 设备接入 DME IQ → Call Home 上送告警 → 平台分析，重大问题自动开单并通知远程专家 → 周期巡检继续查风险 | 案例披露每两周自动巡检一次及自动开单。没有披露支付恢复时间、误派率或减少的停机时长。[华为客户案例](https://e.huawei.com/cn/case-studies/solutions/storage/is-bankasi-sureclerini-dme-iq-ile-donusturuyor) |
| 交通银行，华为 DataMaster | 工程师手动查多套数据、凭经验找异常 | 自然语言分解任务 → 调 API、检索知识 → 规则处理常见模式，统计和语义信息支持深入分析 → 返回异常线索、报告和建议供工程师处理 | 项目披露单轮问答准确率超 90%，分钟级锁定异常线索。未披露全部生产故障的根因命中分母、人工复核耗时或业务恢复时间。[华为与交通银行项目](https://e.huawei.com/cn/case-studies/solutions/storage/bank-of-communications) |
| 浙江移动，中兴承载网排障 | 大量关联告警涌入，配置问题与需进站的硬件问题处理路径不同 | 告警过滤聚类 → 模型结合承载拓扑定界 → 配置类在数字孪生中模拟后处理，设备类通过移动端给现场工程师维修指导 | GSMA 报告此场景根因识别准确率超过 90%；公开节选未给出事件数和故障类别分布。不能转为存储阵列准确率。[GSMA 2026 报告，印刷页 29](https://www.gsma.com/get-involved/gsma-foundry/wp-content/uploads/2026/03/Innovation-Report-2026-hr-b.pdf#page=33) |
| 三菱汽车，Kyndryl Bridge 托管运营 | 告警触发人工叫人，日常值班难以腾出精力改造自动化 | 导入服务器、存储和网络资产与监控 → 按事件量识别重复问题 → 专门团队维护剧本 → 通过 ChatOps 召集负责人、运行处置 → 每月复核事件及自动化目标 | 2022-10 至 2024-03，月事件量由约 3,200 降至 1,100；末期的 1,100 起中 37% 自动恢复。案例另列 ChatOps 后平均故障恢复由 2 小时降至 35 分钟。属于综合托管范围。[Kyndryl 与三菱汽车案例，第 3–4 页](https://www.kyndryl.com/content/dam/kyndrylprogram/doc/en/2024/mitsubishi-motors.pdf#page=3) |
| 支付编排商 FreedomPay，跨企业排障 | 交易问题发生后，商户和平台可能花数天确认责任落在哪边 | 统一可观测平台 → 为客户开放按租户隔离的视图 → 双方用同一时间窗和业务标签查问题 → 每周收集反馈调整 | 客户负责人披露平均解决时间先由 22 天降至 2 天、再到 2 小时。材料将改善联系到共享可观测性与协作，未拆分 AI 的贡献。[FreedomPay 负责人复盘](https://www.dynatrace.com/resources/ebooks/shared-dashboards-shared-understanding/) |

**横向判断。** 最容易复用的是三种具体交付：把已知风险转为主动支持工单，把跨团队的问题交给有证据的首接人，以及把经验证的重复操作交给受控剧本。三者依赖的分别是厂商遥测和支持网络、可靠的业务依赖映射、可审计且有人维护的处置流程。会对话的 Agent 已有金融客户实例；上述项目的公开数字不足以证明跨任意厂商、任意业务的无人故障恢复。[İşbank](https://e.huawei.com/cn/case-studies/solutions/storage/is-bankasi-sureclerini-dme-iq-ile-donusturuyor) · [交通银行](https://e.huawei.com/cn/case-studies/solutions/storage/bank-of-communications) · [三菱汽车](https://www.kyndryl.com/content/dam/kyndrylprogram/doc/en/2024/mitsubishi-motors.pdf#page=3) · [浙江移动](https://www.gsma.com/get-involved/gsma-foundry/wp-content/uploads/2026/03/Innovation-Report-2026-hr-b.pdf#page=33)

## 2. TOP 厂商怎样选

全球采用**同一季度、同一市场、按厂商收入**的 IDC 2026 年第二季度全球外部 OEM 企业存储系统榜。中国市场同时给出企业级存储与软件定义存储（SDS）两种口径，保留原发布方和周期。存储份额用于选取有代表性的设备厂商，不能当作 AIOps 份额。[IDC 原始榜单，Overall External Storage Market Standings](https://www.idc.com/resource-center/press-releases/2q2026-ess-tracker/)

| 市场与时期 | 入选对象 | 公开口径 |
|---|---|---|
| 全球外部 OEM 企业存储，2026 Q2 | Dell 23.8%、华为 11.3%、NetApp 9.6%、Everpure（Pure Storage）8.1%、HPE 6.8% | 同表前五，覆盖全部四家海外头部及华为。[IDC 原表](https://www.idc.com/resource-center/press-releases/2q2026-ess-tracker/) |
| 中国企业级存储，2025 全年 | 浪潮信息（IEIT Systems） | 厂商转引 IDC，销售额份额 10.5%、出货量 10.6%，原文措辞为“中国市场前二”；公开页未给完整全国厂商表。[浪潮信息原文](https://www.ieisystem.com/about/news/22351.html) |
| 中国软件定义存储，2025 全年 | 新华三（H3C） | 厂商转引 IDC，全年份额 11.1% 居第二。这个子市场与上一行不共用分母。[新华三原文](https://www.h3c.com/cn/d_202605/2847598_30008_0.htm) |

## 3. 存储厂商能力及客户买到的输出

| 厂商／能力 | 输入与分析范围 | 给谁什么输出、下一步怎么用 | 现场限制与可验指标 |
|---|---|---|---|
| Dell AIOps Observability（早期名称 CloudIQ） | 系统配置、性能和容量历史；支持的阵列上，联合时延、IOPS、带宽比较负载变化和资源争用 | 存储管理员取得性能影响分析、争用线索、容量将满预测；公开 API 可供外部系统取性能、容量等数据 | 核型号和版本。例如 PowerScale 性能影响检测要求 9.4.0.0 或更高。可用已确认的争用和正常业务高峰回测误报、定位对象及提前量。[技术白皮书，支持矩阵及性能影响分析](https://www.delltechnologies.com/asset/en-gb/products/storage/industry-market/dell-aiops-a-detailed-review.pdf#page=15) · [API 参考](https://developer.dell.com/api/export-pdf/6666136/version/1.1.0?uuid=807bd70d-d125-4ee6-9a41-4f61af66cffa#page=1) |
| NetApp Active IQ Unified Manager | 对 ONTAP 工作负载按集群组件分析争用，区分受影响负载与施加载荷的工作负载 | 给 DBA/存储组具体受害工作负载、争用组件和候选负载，指导错峰或资源调整，再重测 | 文档说明性能按五分钟间隔收集分析；短时尖峰需用更细的现场数据佐证。衡量正确辨认受影响卷和干扰负载的比例。[组件与采集粒度](https://docs.netapp.com/us-en/active-iq-unified-manager/performance-checker/concept_cluster_components_and_why_they_can_be_in_contention.html) · [负载角色](https://docs.netapp.com/us-en/active-iq-unified-manager-918/performance-checker/concept_roles_of_workloads_involved_in_performance_incident.html) |
| Everpure（Pure Storage）Pure1 | 阵列性能、容量与历史增长，模拟增加工作负载或改变硬件 | 规划人员得到预测的容量和负载影响，用来比较迁移、扩容及维持现状几种方案；可导出指标和资产 | 预测依赖未来负载与假设，建议用预测当日冻结的结果对比实际；记录预测误差及采购周期前可预警的事件。[Pure1 Meta 工作负载模拟](https://blog.everpuredata.com/products/pure1-meta-workload-simulations/?print=print) · [Pure1 支持文档](https://support.everpuredata.com/p/pure1) |
| HPE InfoSight | 设备群遥测、版本和组件组合；将支持人员确认的故障特征用于同类安装环境 | Nimble 白皮书给出虚拟接口卡互操作问题的例子：工程师识别 FC 恢复机制风险，将特征匹配与规避措施应用到其他环境 | 匹配已知模式时价值明确，新增型号和固件要核覆盖；Alletra 9000 可检查遥测连接设置。衡量适用设备数、确认风险和处理完成数。[HPE 预测支持实例，第 7 页](https://www.hpe.com/content/dam/hpe/download/pdf/gated/Storage/PUB-10586-Six-Nine-White-Paper.pdf?cc=il&ll=en#page=7) · [Alletra 连接设置](https://support.hpe.com/hpesc/public/docDisplay?docId=a00118628en_us&page=GUID-AD092ED8-8839-472E-9F12-3A3058EEA3F5.html) |
| 浪潮信息 infinistor | 面向其存储平台多设备纳管，公开能力包括容量预测、故障诊断、硬盘故障预测和远程巡检 | 运维团队获取健康与风险信息并执行巡检、容量或硬件处理 | 产品页没有给某具名客户磁盘预测的命中率、误换盘率。现场按盘型、固件、实际失效日期及换盘记录核算。[infinistor 产品说明](https://www.ieisystem.com/product/storage/9775.html) |
| 新华三 UniStor | X10000 系列支持集群监控告警与故障域隔离；另有 CF6000 阵列资料明确集成 InfoSight，分析主机/虚机到存储的瓶颈 | SDS 管理员取得集群异常；指定阵列产品可给健康预警和处理建议 | 两条产品线分别核功能。SDS 市场排名不能证明 X10000 具备 CF6000 所有预测功能，也不能把集成 InfoSight 算成两套独立算法。[X10000](https://www.h3c.com/cn/Products_And_Solution/Storage/H3C/Products/Mass_Storage_Device/Products_Series/Software/H3C_UniStor_X10000/) · [CF6000](https://wwwsg.h3c.com/cn/Products_And_Solution/Storage/H3C/Products/All-flash_Storage_Array/Products_Series/CF6000/) |
| 华为 DME、DME IQ、DataMaster | DME 管理华为及适配的第三方资源，开放南北向 API；DME IQ 是云端主动运维；DataMaster 在交行项目调用 API、知识库作分析 | 客户资源视图和运维报告、厂商支持工单、面向工程师的诊断建议，分别有公开依据 | 实机验第三方设备对象级指标、历史保留、云连接、开单权益和 Agent 可调用接口；记录证据覆盖、开单成功、首次定界。[DME 产品说明](https://e.huawei.com/cn/products/storage/data-management) · [DME IQ](https://e.huawei.com/cn/products/storage/data-management/eservice) · [开单实例](https://e.huawei.com/cn/case-studies/solutions/storage/is-bankasi-sureclerini-dme-iq-ile-donusturuyor) · [Agent 实例](https://e.huawei.com/cn/case-studies/solutions/storage/bank-of-communications) |

## 4. 华为计算与数通如何参加一次联合诊断

| 团队与工具 | 本域可回答 | 跨域时交出什么 | 待补的一段 |
|---|---|---|---|
| 计算，iBMC + FusionDirector | iBMC 提供服务器硬件监控、故障诊断和预测。FusionDirector 做服务器生命周期管理，部分支持能力涉及告警远程监控和自动开单 | 服务器标识、部件告警、故障时间、硬件健康和维护记录；由计算组核实是否同一业务节点 | 数据库锁、应用提交等待、哪笔支付已入账另有数据源。先核服务器型号、软件版本及支持服务权益。[iBMC](https://e.huawei.com/cn/products/computing/kunpeng/accessories/ibmc) · [FusionDirector](https://e.huawei.com/cn/products/computing/kunpeng/accessories/fusiondirector) |
| 数通，iMaster NCE-FabricInsight + NCE-Fabric | 数据中心网络遥测、应用流分析与路径可视。FabricInsight 识别网络异常，Fabric 可配合推荐处置预案 | 受影响流、路径、设备、异常时间和依据；由网络组核查变更与故障影响 | IP 数据中心网和 FC SAN 的可见范围不同。FC 交换机的端口、链路错误与分区应从适配的 SAN 工具采集。[FabricInsight 产品页](https://e.huawei.com/cn/products/network-analysis/fabricinsight) · [NCE-Fabric 产品资料，第 8 页](https://e.huawei.com/marketingcloud/pep/asset/20000001/Material/c85fa13078da4979bbee3ddf893b3d2f/M3T1A590N1110502222466388052/iMaster%20NCE-Fabric%20V100R024C10%E4%BA%A7%E5%93%81%E5%BD%A9%E9%A1%B5_%E5%AE%A2%E6%88%B7%E7%89%88__25H1_.pdf#page=8) |
| 存储，DME / DME IQ 与一线支持 | 受管对象的容量、性能、风险与支持工单 | 卷/存储池标识、受影响主机、指标时间窗；云端服务可在支持范围内发起重大问题工单 | 业务进程到卷的对应、应用级恢复检查须由客户提供。第三方系统纳管后应逐项试读指标。[DME](https://e.huawei.com/cn/products/storage/data-management) · [DME IQ 运行实例](https://e.huawei.com/cn/case-studies/solutions/storage/is-bankasi-sureclerini-dme-iq-ile-donusturuyor) |

**以支付系统响应变慢为例（建议的集成方式）。** 交易组给出受影响服务、主机和时间窗；计算组检查是否恰逢节点故障，数通组按对应 IP 流查看路径，存储组核对实际映射卷的写时延。若主机等待升高、多个卷正常而同一路径的网络指标异常，联合工单应标出待核的网络段；若数据库实例被锁、三域无对应异常则转 DBA。三方证据引用、确认人及业务复测结果统一写入客户工单。公开产品页分别证明域内能力，未证明上述产品在所有版本下开箱即能完成联合定责。[计算](https://e.huawei.com/cn/products/computing/kunpeng/accessories/ibmc) · [数通](https://e.huawei.com/cn/products/network-analysis/fabricinsight) · [存储](https://e.huawei.com/cn/products/storage/data-management) · [跨域问题关联参考](https://docs.dynatrace.com/docs/dynatrace-intelligence/root-cause-analysis/concepts)

## 5. 运维服务供应商卖什么，服务成熟到哪一步

| 供应商及实例 | 可核实的交付 | 哪部分可借鉴 | 商业与证据边界 |
|---|---|---|---|
| Kyndryl／三菱汽车 | 专门自动化团队、持续监控、事件分析、剧本和 ChatOps、月度事件和自动化目标 | 客户值班照常进行；服务团队消除反复出现的问题，并按月核真实恢复事件。结果见本章第一节 | 有具名客户、有跨期结果，公开材料未披露单项计价、准确率或存储专项收益。[客户案例](https://www.kyndryl.com/content/dam/kyndrylprogram/doc/en/2024/mitsubishi-motors.pdf#page=3) |
| NTT DATA／SPEKTRA 托管网络 | 在托管网络场景把用户体验和连接遥测、事件关联、工单信息补全与运维响应结合 | 可在工单中交付从用户设备到应用目的端的证据，减少人工收集 | 材料说明托管范围和技术机制；未提供同口径存储工单效果对照。[NTT DATA 托管方案](https://dam.nttdata.com/api/public/content/Unlock-network-optimization-with-SASE-and-AIOps?v=a0907ff0#page=4) |
| 神州信息／深交所 | 以 ServiceJet-iAuto 建跨数据中心自动化运维平台，覆盖网络、存储、服务器、操作系统及数据库等 | 可学习多业务流程编排、执行记录与集中审计，在客户已有系统上交付可移交的流程 | 具名证据支持平台建设与整合；该项目按年运营 AI 模型或达到某根因命中率未获证实。[深交所案例](https://www.dcits.com/fintech/pdf/01/03.pdf#page=7) |
| 国内金融客户实际采购的对照 | 国开行安徽分行公开采购 2024–2027 年 IT 运维外包，含设备、网络、机房日常运维和支持记录 | 检查现有驻场与合同已包含的采集、首响、派单和维保；新服务须明确新增工作 | 采购公告能证明传统运维支出，无法换算 AI 定界单价或续费意愿。[国开行成交公告](https://cg.cdb.com.cn/cmsjieguo/d549f4ad303446fb9b72f2023b6465ca.html) |

**对存储专业服务的含义。** 客户已有 DME 告警、Call Home 与维保时，自动开单已有交付依据。可单列评估的是一类反复错派、反复发生或恢复后仍有业务遗漏的事件：服务方修正对象映射和取证方法，在下一批独立工单上验证首派及业务复测，并移交给值班员。若现有合同已经覆盖且效果达标，或客户无同类历史事件，公开案例不足以支持再售一份运营服务。交付件与验收方法见[实施与验收](delivery-and-validation.md)。
