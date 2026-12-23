# 存储与基础设施 AIOps｜近三年客户架构调研

**图源窗口为 2023 年 12 月 11 日至 2026 年 12 月 11 日。** 以原图的公开日期为准，另记载部署、试点或研究验证的范围。正文先看客户的平台和依赖结构，再看监测深度、关联范围、控制权限与 AIOps 实际用途。每张图解都附原图或准确的 PDF 页码。

## 原图索引

| 行业 | 近三年公开的原图 | 存储在图中的位置 |
| --- | --- | --- |
| [金融](#recent-finance) | 工行，2024-07-15。图 1 统一 IT 监控总体框架、图 2 告警关联立体化全景示意。 [工行原文](https://www.fcc.com.cn/art/jrxxh/76/12400.shtml) | 图 1 将存储列入平台类监控对象。图 2 给出上下层与横向调用的关联机制。 |
| [智能制造](#recent-manufacturing) | 奥迪 EC4P，2026-01。ARC 白皮书 PDF 第 12 页网络与监控、第 14 页 VCF 管理。 [第 12 页](https://www.vmware.com/docs/vmware-building-audis-ec4p-platform-for-shop-floor-virtualization#page=12) · [第 14 页](https://www.vmware.com/docs/vmware-building-audis-ec4p-platform-for-shop-floor-virtualization#page=14) | 存储是工厂边缘云的生产承载资源，原图分别定位了资源管控与网络监控组件。 |
| [运营商](#recent-carrier) | 德国电信 HTC，2026-02。图 3 总体架构，PDF 第 11 页、印刷页 8。 [白皮书原图](https://www.analysysmason.com/contentassets/e21ff83677124e259b0e1e42d6fef65b/analysys_mason_dt_htc_project_feb2026_rma16.pdf#page=11) | BM4X 把存储与计算、网络硬件纳入电信云基础资源供给。 |
| [互联网](#recent-internet) | Uber CorpNet，2026-01-06，图 1 总体设计。腾讯参与的 FAST ’26 FailureMiner，2026-02，图 3 故障预测架构、§5.6 线上部署。 [Uber 原图](https://www.uber.com/gb/en/blog/from-monitoring-to-observability-cloud-native/) · [FAST 论文第 7 页](https://www.usenix.org/system/files/fast26-wang-shuyang.pdf#page=7) | Uber 图体现企业设施采集和告警处理。腾讯论文补上单块 SSD 的预测与线上预警。两套系统分别取证。 |
| [医疗](#recent-medical) | 复旦大学附属中山医院，2026-05-07，一体化运维架构。北京积水潭医院，2026-07-01，图 5 多院区超融合集群、图 4 存储网络监控。 [中山医院平台原图](https://www.infoeyechina.com/static/upload/images/20260507/1778133354695451107.png) · [积水潭院方案例](https://www.chima.org.cn/Html/News/Articles/17897.html) | 中山医院披露纳管 19 套存储设备，积水潭公开了分配存储和观测接入网络 RTT 的证据。 |

**这五组图的侧重点不同。** 工行、Uber 和中山医院有平台处理链，奥迪和德国电信侧重生产承载及运维组件的位置，积水潭补充资源管控和存储网络观测。腾讯的图给出明确的盘级 AI 专项。用这些图比较时，分别核验**存储是否进入监控、能否关联上层服务、是否有已执行的存储动作**。

<a id="recent-finance"></a>

## 金融｜工商银行统一 IT 监控

![工行统一 IT 监控与立体关联图解](figures/recent-finance-architecture.svg)

**两张原图分别说明架构和关联。** 图 1 从底部监控对象出发，由机房基础设施、网络、平台、应用和安全等专业条线采集数据，通过通用计算处理时序、日志、调用链和告警，再由专业监控与集中监控呈现给值班和相关专业人员。存储在图中的平台类监控对象内。图 2 纵向连接基础设施、网络、IaaS、PaaS、应用与业务层，横向以应用节点间的服务访问关系组织群组。图中园区 A、B 为机制示意。 [图 1 原图](https://www.fcc.com.cn/KE/U/image/20240715/2024071516060369369.jpg) · [图 2 原图](https://www.fcc.com.cn/KE/U/image/20240715/20240715160612381238.jpg) · [2024-07-15 工行团队原文](https://www.fcc.com.cn/art/jrxxh/76/12400.shtml)

| 看多深、关联多远 | 能管到哪 | AIOps 与剩余问题 |
| --- | --- | --- |
| 平台把采集、标识、指标和事件按标准处理，通过纵向层次和横向服务关系辅助判断影响。原图确认存储纳入专业监控对象，具体阵列、卷、SAN 路径和到应用实例的逐级映射有待核实。 | 2024 年原文披露集中处理告警及联动应急和自愈场景；同一机构随后公开的采控底座资料进一步说明统一 Agent、任务执行与标准作业流水线。阵列原生配置写入范围需要另外验证。 | 已披露机器学习动态阈值、日志异常自发现。解决的是手工阈值灵敏度与日志解析规则维护问题；识别跨层影响还依赖完整、有效的对象关系。 [统一监控实践](https://www.fcc.com.cn/art/jrxxh/76/12400.shtml) · [采控底座，2026-01-07 公开网页](https://www.fcc.com.cn/art/jrxxh/74/13130.shtml) |

<a id="recent-manufacturing"></a>

## 智能制造｜奥迪 EC4P 工厂边缘云

![奥迪边缘云承载、网络观测与资源管理图解](figures/recent-manufacturing-architecture.svg)

**两张原图把生产承载和运维组件放进了同一个工厂场景。** 第 12 页由薄终端、机器人等车间对象，经工业交换机和两套 Fabric 通往边缘数据中心。图中网络时延遥测由 PCA 提供，Catalyst Center 承担网络控制，Splunk 标注为全栈监控。第 14 页把计算、存储、网络与 Operations、Automation、Security 画在 VCF 栈内，上面承载 vPLC、HMI、质检等应用。 [ARC 白皮书，第 12 页](https://www.vmware.com/docs/vmware-building-audis-ec4p-platform-for-shop-floor-virtualization#page=12) · [第 14 页](https://www.vmware.com/docs/vmware-building-audis-ec4p-platform-for-shop-floor-virtualization#page=14)

| 看多深、关联多远 | 能管到哪 | AIOps 与剩余问题 |
| --- | --- | --- |
| 明确到车间终端、工业网络、边缘云与应用，能看到监测虚拟 PLC 到自动化设备网络时延的入口。2026 年 VMware 技术说明将制造状态持久化落到 vSAN 延伸集群和双数据中心同步复制。 | VCF 管理边缘计算、存储和网络及应用部署；网络控制器负责相应网络域。技术说明披露站点故障处理机制，生产写权限和执行回读字段需逐项再核。 | 公开痛点是分散工控机的部署、升级和维护依赖大量现场操作，车间又有确定性连通要求。已披露的虚拟化、遥测与自动化有具体位置；Splunk 是否采集单盘、卷和复制作业、AI 是否参与存储预测或处置、怎样映射到工位，都需要客户侧材料。 [ARC 白皮书](https://www.vmware.com/docs/vmware-building-audis-ec4p-platform-for-shop-floor-virtualization#page=12) · [VMware 技术说明，2026-07-08](https://blogs.vmware.com/cloud-foundation/2026/07/08/inside-audis-factory-transformation-what-arcs-research-reveals/) |

<a id="recent-carrier"></a>

## 运营商｜德国电信 HTC 电信云

![德国电信 HTC 的存储供给、网元承载与自动化架构图解](figures/recent-carrier-architecture.svg)

**图 3 把裸金属供给、网元上云和运维管理画成连续的层级。** BM4X 提供计算、存储和网络硬件，T-CaaS 基于 Kubernetes 承载云原生网元。Cloud Onboarding 负责使应用进入云平台，Automation Solution & Integration 负责将不同网元接入 Automation Core。核心平台含测试、发布编排、可观测与保障能力。白皮书正文还说明网络、计算和网元运行遥测可以传入共享 Kafka 数据管道。 [2026-02 白皮书图 3，PDF 第 11 页](https://www.analysysmason.com/contentassets/e21ff83677124e259b0e1e42d6fef65b/analysys_mason_dt_htc_project_feb2026_rma16.pdf#page=11) · [遥测路径与网元接入，PDF 第 19 页](https://www.analysysmason.com/contentassets/e21ff83677124e259b0e1e42d6fef65b/analysys_mason_dt_htc_project_feb2026_rma16.pdf#page=19)

| 看多深、关联多远 | 能管到哪 | AIOps 与剩余问题 |
| --- | --- | --- |
| 存储在统一硬件库存和资源供给层，监控则同时涉及网络、计算和云原生网元。平台把多厂商网元纳入公共自动化体系。卷、复制组到网元或用户服务的细粒度关系未公开。 | 披露了裸金属配置和网元的发布、升级、伸缩，德国 5G 核心网及部分数据、语音和消息应用已迁移。跨品牌阵列的写入权限及回读证据有待核实。 | 受托白皮书报告 Automation Core 使用 AI 做根因分析、网络保障、预测运维和负载伸缩，具体模型、覆盖率及存储处置实绩未给出。持久的瓶颈是厂商网元与既有网管解耦、共同接口和实时要求。 [Automation Core 与 AI，PDF 第 15 页](https://www.analysysmason.com/contentassets/e21ff83677124e259b0e1e42d6fef65b/analysys_mason_dt_htc_project_feb2026_rma16.pdf#page=15) · [德国电信项目发布，2026-02](https://www.telekom.com/en/newsroom/latest-updates/media-information/2026/2/65-percent-energy-savings-in-5g-core) |

<a id="recent-internet"></a>

## 互联网｜Uber 企业监控与腾讯单盘预测

![Uber 企业监控与腾讯 FailureMiner 两套系统图解](figures/recent-internet-architecture.svg)

**第一张原图适合看企业平台，第二张适合看存储 AIOps。** Uber 工程团队图 1 覆盖 CorpNet 企业内网的设施及内部服务连接，展示采集接口、Telegraf、Prometheus、告警接收及可视化；正文补充 ServiceNow 资产更新经 Elasticsearch 驱动探针配置。腾讯参与的 FAST ’26 论文图 3 从 SSD 遥测特征开始，分群并训练随机森林，提取联合故障判据。论文 §5.6 单独披露了这些判据在线上的使用。 [Uber 原图](https://tb-static.uber.com/prod/udam-assets/ee6a95e2-05d6-54b3-91d7-6729a064a982.png) · [Uber 工程文，2026-01-06](https://www.uber.com/gb/en/blog/from-monitoring-to-observability-cloud-native/) · [腾讯参与的论文图 3，2026-02](https://www.usenix.org/system/files/fast26-wang-shuyang.pdf#page=7) · [线上部署说明](https://www.usenix.org/system/files/fast26-wang-shuyang.pdf#page=12)

| 看多深、关联多远 | 能管到哪 | AIOps 与剩余问题 |
| --- | --- | --- |
| Uber 公开到办公网、数据中心和云的设施采集、资产与监控配置联动及统一告警。腾讯专项到单块 SSD 的遥测、故障模式和告警。对照时，Uber 的指标和告警存储与客户被监控的生产存储分开看。 | Uber 披露了动态更新采集配置。腾讯线上使用提取的联合判据预警，故障盘后续由运维人员处理。论文公开的是生产预警与人工作业，没有披露模型写入阵列配置的权限。 | 腾讯论文报告线上覆盖 **35 万块以上 SSD、超过一年**。已证痛点是失败样本稀少，误报会给大规模数据中心带来无效操作。技术作用是提高可用预警的质量，仍需验证不同型号、低频长尾故障以及预警到实际更换的链路。 [FailureMiner 论文及部署讨论](https://www.usenix.org/system/files/fast26-wang-shuyang.pdf#page=12) |

互联网还可以从数据面核对一张真正的生产存储图。阿里云 NSDI 2026 论文图 2 展示 EBS 从虚拟盘与计算端存储客户端，经代理的流控和事件循环，到分布式存储层的 I/O 路径。流量突发和代理调度都可能拉长尾时延。论文披露了流控和任务调度的生产部署，适合作为不依赖机器学习的存储性能治理证据。 [阿里云 EBS 生产架构图 2](https://www.usenix.org/system/files/nsdi26-hu-chaolei.pdf#page=4) · [生产部署与评估](https://www.usenix.org/system/files/nsdi26-hu-chaolei.pdf#page=12)

<a id="recent-medical"></a>

## 医疗｜中山医院统一监控与积水潭多院区存储管控

![中山医院监控平台和积水潭医院多院区存储管理图解](figures/recent-medical-architecture.svg)

**中山医院的原图能从资源池一直看到运维平台。** K8s 调度计算、存储和网络资源，承载 HIS、PACS、EMR 和临床科研应用。运行状态进入统一监控大屏，资源趋势预测、本地大模型及依赖发现为告警分析和协同处置提供支持。供应商具名案例公布已监控 **19 套存储设备**，并附有医院实屏。CHIMA 公开名单确认该项目由院方和供应商联合申报。 [平台原图](https://www.infoeyechina.com/static/upload/images/20260507/1778133354695451107.png) · [监控实屏](https://www.infoeyechina.com/static/upload/images/20260507/1778133493815917228.png) · [2026-05-07 联合案例](https://www.infoeyechina.com/details/vQkWIL4fNB.html) · [CHIMA 名单](https://www.chima.org.cn/Html/News/Articles/17798.html)

**积水潭的原图验证了另一套系统的资源控制。** 图 5 展示新街口、回龙观、新龙泽资源池通过专线互通并统一管理。图 4 给出存储接入网络 RTT。院方正文将这类指标用于 PACS 流量波动排查，项目于 2025-07 完成既定目标。 [图 5 超融合原图](https://www.chima.org.cn/Sites/Uploaded/Image/2026/07/016391849654122431228123304.jpg) · [图 4 RTT 原图](https://www.chima.org.cn/Sites/Uploaded/Image/2026/07/016391849653176545156731005.jpg) · [2026-07-01 CHIMA 院方案例](https://www.chima.org.cn/Html/News/Articles/17897.html)

| 看多深、关联多远 | 能管到哪 | AIOps 与剩余问题 |
| --- | --- | --- |
| 中山公开到临床应用与服务器、存储及网络的监控和依赖分析，未给逐卷指标及 ID。积水潭公开到院区、资源池、主机、虚拟机、流向与存储网络 RTT。 | 中山公开了算力调度基础与告警协同处置流程。积水潭统一平台可调配服务器、分配存储容量、迁移虚拟机并巡检。设备原生操作权限要按各院的平台及设备型号核实。 | 中山联合案例列出 LSTM／Prophet 资源趋势预测、本地大模型告警聚类和根因建议。模型直接触发自动修复处于测试规划范围。已披露的瓶颈是遗留系统数据标准不一，跨系统融合影响根因判断精度。 [中山医院联合案例](https://www.infoeyechina.com/details/vQkWIL4fNB.html) · [积水潭院方案例](https://www.chima.org.cn/Html/News/Articles/17897.html) |

<a id="recent-comparison"></a>

## 横向比较

| 要回答的问题 | 这批图源给出的结论 |
| --- | --- |
| **企业能看到哪一层？** | 工行和中山医院确认存储进入统一监控。奥迪、德国电信和积水潭分别给到了存储承载、资源供给或存储网络证据。腾讯专项直接到每块 SSD，适合代表**盘级预测**，覆盖的对象范围和企业整体监控不同。 |
| **能从设备关联到上层吗？** | 工行最清楚地公开了纵向和横向关联方法。德国电信公开到网络、云资源和网元；中山、积水潭分别公开到临床应用与资源依赖、资源池和虚拟机网络。卷到应用的逐跳映射在多个案例中仍待现场补证。 |
| **能实际操作什么？** | 可核实的控制包括工行预编排流程、奥迪的 VCF 资源管理、HTC 网元部署与升级、积水潭的容量分配和迁移。各自的执行对象有明确边界。 |
| **AI 的增量体现在哪？** | 工行的例子是学习动态阈值及日志异常，腾讯的例子是单盘预警，中山的例子是资源预测、告警聚类和建议。判断增量需要同一对象、同一事件以及可对照的原有机制和结果。 |

存储 AIOps 最值得核实的仍是**从存储对象追到受影响服务的路径**。平台能检查到设备或单盘时，可先处理设备层风险；要进一步断言某个业务受影响，还需要可靠的卷与主机映射、工作负载关系和应用观测。进入执行阶段，再用目标资源状态与业务结果各自确认恢复。
