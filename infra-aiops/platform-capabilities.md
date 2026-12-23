# 企业运维平台能力与 AIOps 现网对照

公开材料核对至 2026 年 12 月 11 日。按金融、智能制造、运营商、互联网、医疗对照具名样本。研究单位为客户的一套平台或一个已披露的运行场景，范围包括存储、计算、网络及所承载的 IT 服务。不同客户的架构和效果分别引用。

## 企业运维平台如何运行

![企业运维平台的生产承载、采集分析与管理控制架构](figures/platform-capability-architecture.svg)

业务数据沿主机和协议访问卷、文件或对象。运维数据由设备接口、厂商管理器、主机代理和应用采集分别送入企业平台。平台将设备配置、运行指标、日志和事件映射到资源和服务。具备操作能力的组件可以调用受支持的管理接口，记录动作结果并回读目标状态。客户可采用自研系统、通用产品与原厂工具组合。 [SNIA 存储管理模型](https://www.snia.org/tech_activities/standards/curr_standards/swordfish) · [OpenTelemetry 采集架构](https://opentelemetry.io/docs/collector/architecture/) · [原生管理接口和回读示例](https://docs.netapp.com/us-en/active-iq-unified-manager-918/api-automation/concept_ontap_troubleshooting_workflow.html)

| 比较维度 | 架构与能力证据 |
| --- | --- |
| **能看多深** | 标出实际发现、采集或查询的最细对象，包括系统、设备、部件、池、卷、共享、文件、对象或工作负载。写清采集入口、指标类型和已公开的采样粒度。采集目标失联与对象自身故障保留各自状态。 [Prometheus 采集状态](https://prometheus.io/docs/concepts/jobs_instances/) |
| **能关联多远** | 每一跳都需要关系来源。例如卷和主机的映射由管理面提供，主机到应用实例可由部署清单或观测提供。记录是否能追到共享故障域和上层服务，以及拓扑失效时如何发现。 [NetBox 拓扑资料](https://netboxlabs.com/docs/learn/guides/map-network-topology/) · [ServiceNow CMDB 关系映射](https://www.servicenow.com/docs/r/it-operations-management/service-mapping/cmdb-based-mapping.html) |
| **能管到哪一步** | 区分只读查询、监控系统自身配置、发起资源变更和设备状态确认。若一套平台统一分析、另一套工具执行，分别记载执行方、对象和权限。 [NetApp REST 操作角色](https://docs.netapp.com/us-en/active-iq-unified-manager-918/api-automation/concept_rest_services_offered_in_unified_manager_apis.html) · [设备任务和配置回读](https://docs.netapp.com/us-en/active-iq-unified-manager-918/api-automation/concept_ontap_troubleshooting_workflow.html) |
| **AIOps 实际做了什么** | 先识别源材料证明的机制，比如模型检测、故障预测、候选根因或智能体调查。再核对它的输入、产出、是否用于生产、是否触发动作、有没有复测。规则和编排也要单独描述，便于判断模型带来的增量。 |
| **有哪些痛点** | 用事故、工程论文或项目说明指出原先的困难及实际影响。公开采用 AI 的案例要核对仍未覆盖的故障、对象和操作。公开只披露传统机制的案例要说明现有机制能处理的范围及已经暴露的缺口。 |

**AI 证据按场景记录。** 具名案例中已有生产使用的，写到观察得到的最后一步。仅有产品功能或演练的，沿用其范围。只披露规则、脚本或人工操作的，记录这些已知机制，企业其他环节的 AI 使用情况保持未知。混合 IT 效果、存储设备效果和业务恢复效果使用各自的分母。

## 五个行业的平台能力对照

| 行业 | 平台能看多深、关联多远 | 管到哪一步，AIOps 做了什么 | 传统机制的痛点与 AI 之后的缺口 |
| --- | --- | --- | --- |
| [金融](#platform-finance) | 广州银行的统一带外平台覆盖阵列、FC 交换机和服务器，并接资产台账。工行样本能将多域监控与应用和业务影响关联。 | 广州银行已有巡检、告警治理及带外操作。工行披露机器学习动态阈值和日志异常检测，并另有预编排应急能力。交行 DataMaster 的具名用例展示 API 取数和诊断建议。 | 多品牌资产核对、固定阈值和跨域取证费时。设备纳管后，跨品牌的卷到应用映射及生产写入权限仍需逐项确认。 [广州银行](https://www.cebnet.com.cn/20240614/102957618.html) · [工商银行](https://www.cebnet.com.cn/20250707/102991589.html) · [交通银行](https://e.huawei.com/cn/case-studies/solutions/storage/bank-of-communications) |
| [智能制造](#platform-manufacturing) | 博世力士乐 LoP2 由中央 PRTG 和远程探针汇聚两地 NAS、服务器、UPS 等设施，公开了历史趋势、组合规则与角色视图。 | LoP2 披露的机制是观测、规则告警和人员排障。另一家客户三菱汽车披露了 Kyndryl Bridge 的事件分析、剧本执行及混合 IT 自动恢复。 | 集团看见各站点的设备后，仍需验证事件能否指到受影响工厂、共享和作业。混合 IT 自动恢复比例的分母涵盖其他基础设施，存储和车间的复测范围需单核。 [博世力士乐 LoP2](https://www.paessler.com/company/casestudies/success-story-bosch-rexroth-and-prtg) · [三菱汽车](https://www.kyndryl.com/content/dam/kyndrylprogram/doc/en/2024/mitsubishi-motors.pdf#page=3) |
| [运营商](#platform-telecom) | 中国电信公开把 5GC 网元、数据中心网络、资源池硬件的指标、日志和告警接入共享运营底座，支持跨层关联。 | 已披露风险预测、配置检查及故障恢复后的网络侧拨测。网元和网络资源由具备相应权限的编排与运维能力处理。 | 网元或资源池告警需要与网络拓扑及服务状态核对，才可分辨触发点与受影响对象。公开材料的对象粒度到网元、数通设备和资源池硬件，从阵列卷或主机路径追到用户影响的映射仍需确认。 [中国电信技术正文](https://www.cww.net.cn/article?id=490561) |
| [互联网](#platform-internet) | 阿里云 Perseus 直接采样单盘时延、吞吐和节点标识。GitHub Spokes 从实际 Git 存储请求失败和心跳判断副本可用性。 | Perseus 在生产中用轻量模型识别慢盘并建议隔离；Spokes 使用确定性机制调整副本读优先级并补副本。 | 单盘相对表现适合检测慢盘，共享 HBA 让整节点同时变慢时模型可能漏判。传统自恢复也依赖覆盖到部分故障，GitHub 在另一条共享数据库路径公开过文件系统部分失败绕过自动切换的事故。 [Perseus 工程论文](https://www.usenix.org/conference/fast23/presentation/lu) · [GitHub Spokes](https://github.blog/engineering/infrastructure/building-resilience-in-spokes/) · [GitHub 共享数据库复盘](https://github.blog/news-insights/company-news/github-availability-report-september-2023/) |
| [医疗](#platform-healthcare) | 耶拿大学医院将设备、存储和 DICOM、HL7 接口放进统一监控视图。积水潭医院的多院区平台可见资源池、虚拟机和网络关系。 | 积水潭公开可调配计算、分配存储和迁移虚拟机。福建中医药大学附属人民医院披露 AI 用于告警关联、日志提取和命令辅助。 | 设备恢复后，检查结果、用药等临床链路仍需验证。公开的网络和接口诊断证据可帮助缩小责任域，后端卷与临床业务的映射和生产操作权限须另核。 [耶拿大学医院](https://www.paessler.com/company/casestudies/success-story-jena-university-hospital-and-prtg) · [北京积水潭医院](https://www.chima.org.cn/Html/News/Articles/17897.html) · [福建院方案例](https://www.ruijie.com.cn/al/yl/931552/) |

在这些样本里，**监控深度、跨层关联和生产操作是三个独立维度**。单盘模型能专注处理慢盘，企业级平台则更擅长让多个团队看到同一组原始证据。即使都使用了 AIOps，部件异常检测、跨域辅助诊断、执行前获取建议和生产自动恢复，也有不同的输入、权限和验收方式。 [Perseus 生产部署](https://www.usenix.org/system/files/fast23-lu.pdf) · [交行 DataMaster](https://e.huawei.com/cn/case-studies/solutions/storage/bank-of-communications) · [三菱汽车案例](https://www.kyndryl.com/content/dam/kyndrylprogram/doc/en/2024/mitsubishi-motors.pdf#page=3)

## 客户平台与现网使用

<a id="platform-finance"></a>

### 金融

公开样本呈现三个互补层次。广州银行把多品牌物理设备采集、资产和带外操作汇聚起来。工商银行把专业监控、应用和业务影响关联起来，联动应急处置。交通银行验证了智能体通过 API 取证和辅助诊断的做法。三个项目各自取证，生产执行权限以各行披露为准。

#### 广州银行｜DC-BIOS 带外管理底座

- **看多深、关联多远**。平台分布式覆盖两地三中心，纳管小型机、刀箱、存储阵列、FC 交换机、网络设备和 x86 服务器。多协议与监控模板采集设备状态、性能、机柜 U 位、能耗等信息，经数字孪生抽象后展示并上送上层运维或业务系统。平台与 CMDB 对接、校对资产台账与实物，管理从规划、上架到下架、报废的生命周期。公开到资产和机柜粒度，跨品牌设备标识规则、LUN 与主机及应用的映射深度待验证。[广州银行数字金融创新案例，2024](https://www.cebnet.com.cn/20240614/102957618.html)
- **管到哪、AI 做什么**。集中界面提供紧急访问、访问控制、KVM、开关机和重启等带外操作。系统自动巡检、生成报告、通知运维人员，对告警过滤、压缩、升级及定位，并与 ITSM 对接开展工单流转。公开材料披露的是模板采集、告警治理和流程自动化，模型、训练数据和模型触发的处置动作未披露。此前存在数十品牌、数千台设备导致巡检慢、资产核对难、故障发现和响应滞后的问题。生产带外操作的分权审批、按设备类别开放的写操作范围及业务恢复确认待验证。[广州银行数字金融创新案例，2024](https://www.cebnet.com.cn/20240614/102957618.html)

#### 工商银行｜统一 IT 监控与全域时空火警图

- **看多深、关联多远**。机房基础设施、网络、平台、应用和安全五类专业系统保留各域采集和告警计算，集中系统归一处理指标、日志、调用链及告警。标准字段包含采集 IP、探测点 ID、指标类型 ID、节点 IP、所属应用等，通过 CMDB 核查监控覆盖度。图计算自基础设施、网络、IaaS、PaaS 延展到应用和业务，横向利用节点服务访问关系关联应用群组。火警图再以统一元数据衔接部署拓扑、容器资源及服务调用，可以按业务场景、资源域等图层查看影响。跨厂牌存储的阵列端口、LUN、主机到业务的稳定身份规则未披露。[工行数据中心运维支持部署名实践，2024](https://www.fcc.com.cn/art/jrxxh/76/12400.shtml) · [工行金融科技研究院云计算实验室署名实践，2025](https://www.mpaypass.com.cn/news/202507/07115109.html)
- **管到哪、AI 做什么**。机器学习用历史时序生成动态告警阈值，并在日志中自动发现异常，改善静态阈值适应性差、日志解析规则维护量大的问题。统一监控经运维服务平台、应急管理系统联动预编排自愈场景。一线可从告警创建工单，火警图提供按场景一键隔离、扩容和切园区。工行另披露在特定场景使用大模型做知识问答、日志及故障报文分析、脚本生成和工单答复。公开实践还需应用方提供运维画像中的关键拓扑，复杂诊断依赖场景规则、决策树和专家经验。模型针对生产变更的独立授权、存储底层自愈及恢复验证覆盖面待核实。[工行统一 IT 监控实践，2024](https://www.fcc.com.cn/art/jrxxh/76/12400.shtml) · [工行智能运维体系建设，2024](https://www.mpaypass.com.cn/news/202410/17120222.html) · [工行火警图实践，2025](https://www.mpaypass.com.cn/news/202507/07115109.html)

- **同一银行已公开的存储关联实例。** 工行自研统一备份平台通过 S3 接入分布式备份存储，记录客户端、策略、作业状态和恢复历史，调度备份任务，周期性在验证环境恢复并检查备份数据。备份系统和存储异常进入集中监控。该文披露的是备份与恢复链，能证明平台对备份作业的控制和验证。 [工行署名的备份架构实践，2022](https://finance.sina.com.cn/money/bank/bank_hydt/2022-06-24/doc-imizmscu8547139.shtml)

#### 交通银行｜与华为联合实践 iMaster DME DataMaster

- **看多深、关联多远、AI 做什么**。联合案例披露用知识图谱与 RAG 支撑任务决策，编排引擎调度计算、存储、基础设施智能体。工程师提出虚拟机 CPU 性能诊断问题后，DataMaster 分解任务、调用相关 API 获取数据，输出分析报告及优化建议。日常日志异常走规则匹配路径，复杂异常结合统计特征、语义编码、大模型及故障知识图谱生成根因线索。结合传统多系统取证、海量日志人工检索，以及复杂故障单靠规则难覆盖、纯模型响应慢的痛点，方案以两条诊断路径处理不同复杂度的任务。[华为发布的交通银行联合案例](https://e.huawei.com/cn/case-studies/solutions/storage/bank-of-communications)
- **管到哪、还缺什么**。可核实的动作是诊断取数、任务编排、报告和建议。该客户的具体设备和卷级采集范围、跨域实体 ID、API 写操作权限、审批与回滚，以及建议采纳后实际恢复比例均未公开。厂商给出的问答准确率属于交互评估，生产根因准确率、修复率和业务恢复时间需用单独案例或指标核验。[华为发布的交通银行联合案例](https://e.huawei.com/cn/case-studies/solutions/storage/bank-of-communications)

**金融对标重点**。分别核验设备层的资产对账和带外权限、全域平台的业务影响映射、模型可调用的诊断接口，以及生产应急动作的触发人、授权和恢复确认。设备遥测统一、业务影响可追溯和生产处置可执行是三项独立的验收能力。[广州银行案例](https://www.cebnet.com.cn/20240614/102957618.html) · [工行火警图实践](https://www.mpaypass.com.cn/news/202507/07115109.html) · [交通银行联合案例](https://e.huawei.com/cn/case-studies/solutions/storage/bank-of-communications)

<a id="platform-manufacturing"></a>

### 智能制造

#### 博世力士乐 LoP2｜PRTG Network Monitor 加现场脚本

- **看得多深。** 德国 Lohr am Main 和 Erbach 两个生产地点通过远程探针接入同一套 Windows 端 PRTG。公开点位包括物理及虚拟服务器、PC、NAS、UPS 和打印机。温湿度用 SNMP 采集，生产标签打印机用自定义传感器接入。案例确认了 NAS 纳入监控，具体到共享目录、卷、磁盘和读写延迟的采样范围未披露。 [Paessler LoP2 客户案例](https://www.paessler.com/company/casestudies/success-story-bosch-rexroth-and-prtg)
- **关联多远、管到哪。** 厂内 ERP 与 MES 共同驱动无纸化生产。运维侧，PRTG 用角色看板统一展示两地数据，保存历史曲线，现场人员用 Sensor Factory 将多个温湿度读数加权计算，按公式告警。资料确认的是跨地点、跨设备采集与规则告警，未显示系统会沿 MES 和存储依赖自动定位受影响的产线，也未披露变更或自动恢复动作。 [LoP2 实施说明和现场负责人访谈](https://blog.paessler.com/prtg-supports-intelligent-manufacturing-at-bosch-rexroth)
- **AIOps 与实际缺口。** LoP2 已披露的机制为探针、脚本、公式与历史趋势分析，现场机器学习未披露。厂商案例记录了生产网络中断会直接影响制造，以及两地复杂依赖需要集中可视化。早期实施说明把备份作业执行监控列为后续工作，未给出恢复验证结果。 [Paessler 客户案例](https://www.paessler.com/company/casestudies/success-story-bosch-rexroth-and-prtg) · [实施范围与当时的后续计划](https://blog.paessler.com/prtg-supports-intelligent-manufacturing-at-bosch-rexroth)

#### 三菱汽车｜Kyndryl Bridge AIOps 与配置自动化

- **看得多深、关联多远。** 三菱汽车在企业基干 IT 引入 Kyndryl Bridge，把既有软件数据汇聚到 IT 健康、服务器趋势、批任务失败和证书到期看板。案例描述的无代理配置管理范围包括服务器、存储、网络的资产信息，最具体的运行数据和自动化实例集中于服务器侧。存储型号、阵列指标、卷与应用的依赖，以及车间 OT 接入均未披露。 [Kyndryl 与三菱汽车 CIO 合作案例，第 2–3 页](https://www.kyndryl.com/content/dam/kyndrylprogram/doc/ja/2024/mitsubishi-motors-ja-jp.pdf#page=3)
- **管到哪、AI 做什么。** 已披露的 AIOps 会分析采集数据，将可预防或可自动处置的事项按优先级呈现在看板。团队通过 ChatOps 查询状态、隔离问题、发起预置处置，并在服务器构建、配置管理、安全健康检查和部分恢复上使用自动化。2024 年 3 月记录的 1,100 起 IT 事件中，37% 自动恢复。案例另报通过 ChatOps 将系统中断平均恢复时间从 2 小时缩短至 35 分钟。数值是该 IT 运维项目口径。模型、准确率及 AI 对整体成效的独立贡献未披露。 [Kyndryl 与三菱汽车 CIO 合作案例，第 3–5 页](https://www.kyndryl.com/content/dam/kyndrylprogram/doc/ja/2024/mitsubishi-motors-ja-jp.pdf#page=4)
- **实际瓶颈。** 各地点原先各有系统和流程，脚本跨站复用依赖统一架构与流程。上线后，案例仍要求逐台检查每日服务器趋势，并由团队每日碰头决定待办动作。零接触运维是当时继续推进的目标。 [Kyndryl 与三菱汽车 CIO 合作案例，第 2–5 页](https://www.kyndryl.com/content/dam/kyndrylprogram/doc/ja/2024/mitsubishi-motors-ja-jp.pdf#page=5)

<a id="platform-telecom"></a>

### 运营商

#### 中国电信 5G 核心网｜自研云网运营系统与多厂商网元

- **看得多深、关联多远。** 中国电信 2021 年披露，新一代云网运营系统用微服务、数据湖和开放总线汇聚 5G 核心网虚拟化网元、数据中心内网络设备、资源池硬件的指标、日志和告警。时序、网络拓扑与告警位置用于做跨层关联，设备资产管理还记录在网状态和容量。这里的容量监控按设备披露，源资料未列出阵列、LUN、复制或存储路径指标。2023 年年报披露该自研系统全面上线，统一控制范围包括 IP、传输与 5G。 [中国电信团队署名《5GC 智慧运营实践与展望》](https://www.cww.net.cn/article?id=490561) · [中国电信 2023 年年度报告](https://www.chinatelecom-h.com/sc/ir/report/annual2023_ashare.pdf#page=19)
- **管到哪、AI 做什么。** 现场用 ARIMA、XGBoost、决策树和神经网络等预测异常和风险，用 SVM、LSTM 配合时序、拓扑规则做跨层故障识别和定位。处置由与厂商核对并适配设备的预置指令实现一键恢复，再由网络拨测探针复核业务。团队在配置稽核及脚本核查的实施描述中报告半年减少 3,000 余项隐患，统计范围为当时的 5GC 项目实践。运营系统的后续规模化进展见 2026 半年报，智能云网操作系统 3.0 已发布，多个高价值场景达到 L4。半年报未逐项列出 5GC、存储故障的自治覆盖。 [中国电信 5GC 实践](https://www.cww.net.cn/article?id=490561) · [中国电信 2026 年半年度报告，第 12 页](https://static.cninfo.com.cn/finalpage/2026-08-21/1225484689.PDF#page=12)
- **实际瓶颈。** 2021 年团队记录了网管资源数据不同步、开通前人工验收慢，也披露一键恢复需要针对多厂商设备逐项适配。在使用现网故障数据评估的 FLAM 研究中，中国电信团队先为最常见的 30 类故障整理定位知识，长尾故障要靠专家反馈和持续更新补齐。研究未给出生产中可自动处置的比例。 [中国电信 5GC 实践](https://www.cww.net.cn/article?id=490561) · [中国电信研究团队 FLAM，第 6 页](https://d197for5662m48.cloudfront.net/documents/publicationstatus/202217/preprint_pdf/ec726c54413bb38a5978fbde6ca6626d.pdf#page=6)

#### 德国电信 HTC｜自研编排、开源组件和厂商网元

- **看得多深、关联多远。** 2026 年公开白皮书记载，德国电信已迁移 5G 核心网及部分数据、语音、消息应用。BM4X 在德国逾十座数据中心将计算、存储和网络硬件纳入标准化库存和 API 供应，T-CaaS 为云原生网元提供 Kubernetes。网络底座、计算、网元的运行遥测可进入共享 Kafka 管道，Amdocs 的网元微服务直接输出告警、日志和指标。资料的存储证据到硬件库存与供给层，阵列、卷、复制组和上层网元的逐级运行关联未披露。 [Analysys Mason 受托 HTC 白皮书，第 9–13、16 页](https://www.analysysmason.com/contentassets/e21ff83677124e259b0e1e42d6fef65b/analysys_mason_dt_htc_project_feb2026_rma16.pdf#page=12)
- **管到哪、AI 做什么。** BM4X 可自动下发固件和硬件配置、管理 IP、更新库存，Automation Core 用自研 OCAS、GitOps 和 Kubernetes Operator 编排多厂商网元的发布、升级和扩缩。白皮书另记载 Automation Core 已用 AI 做根因分析、网络保障、预测式运维及负载伸缩，未披露具体模型、覆盖工作负载、准确率或阵列处置。语音应用软件验证和发布由 6–9 个月缩短到 7 天，属于平台整体成效。 [HTC 白皮书，第 11–12、17 页](https://www.analysysmason.com/contentassets/e21ff83677124e259b0e1e42d6fef65b/analysys_mason_dt_htc_project_feb2026_rma16.pdf#page=15)
- **实际瓶颈。** 部分厂商网元仍需适配，特别是原有专用网管的解耦、开放接口以及声明式生命周期管理。各功能上线还要权衡时延、性能与韧性。 [HTC 白皮书，第 10–12 页](https://www.analysysmason.com/contentassets/e21ff83677124e259b0e1e42d6fef65b/analysys_mason_dt_htc_project_feb2026_rma16.pdf#page=13)
- **同一运营商的独立 AI 部署。** 基于 Gemini 的 RAN Guardian 自 2025 年 11 月在德国无线接入网运行，首月在圣诞市集场景触发逾 100 次自动处置。跨接入、传输和核心域的 MINDR 在 2026 年 10 月 5 日投资者日用 VoLTE 告警演示，公司当日将其称为计划于年底在德国投产首个用例的 MVP。与 HTC 的集成未披露。 [德国电信 RAN Guardian 与 MINDR 通告](https://www.telekom.com/en/newsroom/latest-updates/media-information/2026/2/mindr-ai-agents-in-telekom-network) · [德国电信 AI 投资者日官方实录，第 15–17 页](https://corporate-media.telekom.com/adobe/assets/urn%3Aaaid%3Aaem%3A5f06dc2a-d1c8-491d-a4ad-c2ae675f9310/original/as/DT%20AI%20Investor%20Day%20-%20Transcript.pdf?attachment=true#page=15)

<a id="platform-internet"></a>

### 互联网

GitHub 与阿里云公开的系统，分别展示了仓库副本的规则自愈，以及从应用网络到单块物理盘的专用运维能力。实际管理深度随组件而变。仓库读路由、存储节点流量、NVMe 控制器与现场换盘分别由有权限的系统和团队操作。

**GitHub 的规则自愈。** 自研 Git 存储 Spokes 将仓库副本分散到不同机架。应用服务器以实际 Git 请求和文件服务器心跳为信号，连续三次请求失败就把对应节点降到读副本候选末位，心跳成功后将其标为在线。每个应用服务器单独记录到各文件服务器的状态，通过比较哪些访问路径同时失败，辅助定界到应用服务器一侧或文件服务器一侧。公开案例中，一台预发布应用服务器无法解析文件服务器的 DNS 名称，其余应用服务器照常运行。Spokes 能自动修复不一致的仓库副本、为副本数不足的仓库补副本，并以多数副本一致作为提交写入的条件。公开的写操作落在 Git 仓库和存储节点层。 [GitHub Spokes 工程说明，2016](https://github.blog/engineering/infrastructure/building-resilience-in-spokes/)

**已知规则的盲区。** GitHub 另一套共享数据库在 2023 年遇到系统盘不可达，主机底层文件系统写入出错，影响登录、Actions、API 等服务。自动切换未识别这种部分失效。首个告警后 17 分钟由人员发起切换，2 分钟后完成，随后团队补上该类故障的检测和切换逻辑。同类灰故障需要用真实请求、存储写入和复制状态一起验证，才能区分“主机仍有响应”和“关键数据路径还能服务”。 [GitHub 2023 年 9 月事故复盘](https://github.blog/news-insights/company-news/github-availability-report-september-2023/)

**阿里云的原生运维。** 自研 Pangu 在客户端根据 I/O 结果绕开不可服务或延迟过高的存储节点，分别维护 TCP 和 RDMA 路径的避让名单，通过 I/O 探测决定何时恢复流量，并限制同时被避让的节点数。应用网络诊断系统 AND 另外从 TCP 重传关联微服务、容器、主机与虚拟或物理网络路径，做到分钟级异常检测及责任分派。本地 NVMe 虚拟化系统 Spool 则有设备操作权限。它以 SMART 和错误码区分介质故障与数据链路错误，前者隔离设备并报告给运维人员换盘，后者直接复位该 NVMe 控制器并按日志重提交未完成 I/O。三套系统之间是否统一调度、诊断系统能否下发交换机配置，公开资料未交代。 [Pangu §3.3](https://www.usenix.org/system/files/fast23-li-qiang_more.pdf#page=8) · [AND 生产论文](https://www.usenix.org/conference/atc24/presentation/wang-zhe) · [Spool §6 设备处置](https://www.usenix.org/system/files/atc20-xue_0.pdf#page=10) · [Spool §7.7 生产部署](https://www.usenix.org/system/files/atc20-xue_0.pdf#page=12)

**已上线的 AIOps。** 阿里云 Perseus 在存储节点上按盘采集 15 秒粒度的吞吐和时延，论文披露的观察窗口为每日 3 小时。它用轻量回归模型按工作负载调整时延基线，再按超限程度及持续时间把异常片段合并为慢盘事件，给出隔离和硬件检查建议。论文报告对 24.8 万块盘进行 10 个月监测，发现 304 个慢盘案例，论文所报告的已隔离案例中，节点写入 P99.99 时延下降约 48%。其中两个集群的慢盘反复出现在相同逻辑盘位，工程师进一步追到宿主机 CPU 调度抢占，修改调度后恢复。用于预测将来故障的 RODMAN 则是另一条生产链路，以 SMART、操作系统日志和工单为输入，针对有可学习先兆的故障训练预测模型。公开资料确认 Perseus 的处置建议和 RODMAN 的预测链路，模型触发自动换盘或直接修改设备配置的权限仍待核实。 [Perseus §§2.2、4.4–4.5、5.6–7](https://www.usenix.org/system/files/fast23-lu.pdf) · [RODMAN §§I–II、IV](https://arxiv.org/pdf/1912.09722)

**仍待解决的问题。** 固定阈值容易把负载变化当作磁盘异常，同节点横向对比虽然能减少这类噪声，却可能在共享 HBA 故障导致整机盘一齐变慢时失效。预测链还要处理缺失 SMART 样本、故障标签和型号差异。阿里云 2026 年的 EBS 生产研究进一步发现，少量虚拟盘的突发流量可把尾延迟扩散到集群，系统低负载时事件循环线程的调度也会拉长尾延迟。由这些案例可知，同一“慢”现象可能从虚拟盘负载、CPU 调度、网络路径或物理盘产生。处置前要把受影响的业务请求、存储节点和盘、主机与网络路径对齐，并用实际读写、尾延迟及副本健康状态核验恢复。 [Perseus §§3、6–7](https://www.usenix.org/system/files/fast23-lu.pdf) · [RODMAN 生产数据质量分析](https://arxiv.org/pdf/1912.09722#page=3) · [阿里云 EBS 生产研究，NSDI 2026](https://www.usenix.org/conference/nsdi26/presentation/hu-chaolei)

<a id="platform-healthcare"></a>

### 医疗

医疗样本能核实三种不同能力。耶拿大学医院统一监测临床接口与 IT 资源，北京积水潭医院集中操作多院区计算与存储，福建中医药大学附属人民医院用 AI 协助跨厂商诊断。比较时同时观察临床系统可用性、资源控制权限和医护业务恢复这三条证据。

#### 德国耶拿大学医院｜选用 Paessler PRTG

- **看多深、关联多远**。三个远程探针将分散站点汇聚到同一 PRTG 实例，约 1.2 万个传感器覆盖服务器、交换机、路由器、存储、VoIP、LAN 和 VMware。DICOM 探针覆盖 MRI、CT、超声、视频内镜和 DICOM 路由关键环节，HL7 探针监测 HIS、RIS、LIMS 之间的传输，案例称探测过程不读取个人数据。统一实例和仪表板支持跨域观察，尚未披露设备、临床接口、影像队列和后端存储卷一一对应的身份或依赖模型。[Paessler 具名客户案例，含院方 IT 人员说明](https://www.paessler.com/company/casestudies/success-story-jena-university-hospital-and-prtg)
- **管到哪、AI 做什么**。院方用关键链路探测报警提示工程师介入，按角色提供状态视图，并用磁盘空间、CPU、内存趋势辅助容量计划。传统痛点来自术中图像中断及影像设备、路由、网络、存储、虚拟化的故障传导。公开动作停在监测、告警、容量依据和人工处置，院方采用的模型、远程处置权限及临床服务恢复验证未披露。[Paessler 具名客户案例，含院方 IT 人员说明](https://www.paessler.com/company/casestudies/success-story-jena-university-hospital-and-prtg)

#### 北京积水潭医院｜多院区统一资源管控平台

- **看多深、关联多远**。三个院区分别保有各自超融合和虚拟化资源池，由一套逻辑控制面汇聚 CPU、内存和存储剩余空间等指标。平台原生采集虚拟网络流量，观察主机与虚拟机的源端、目的端和端口，结合存储网络往返时延排查 PACS 流量波动。HIS、EMR 虚拟机使用专属通信标签，支撑微分段访问控制。公开的关联粒度包括资源池、主机、虚拟机、通信端口和业务标签。[中国医院协会信息专业委员会发布的院方案例，2026](https://www.chima.org.cn/Html/News/Articles/17897.html)
- **管到哪、AI 做什么**。运维人员通过统一界面调配服务器资源、分配存储容量、进行跨集群虚拟机热迁移。平台提供自动巡检和预警，利用历史流量建模辅助高峰预判。院方披露了通过配套迁移工具上线受控试点及逐步推广，另披露了微分段先记录、再对非关键业务阻断、最终在低峰期切换核心业务的路径，并配应急回退预案。异构资源闲置、跨院区调度低效和迁移过程业务连续性是公开痛点。流量预测的算法细节、跨院区调配的触发与授权规则、临床接口到物理设备或存储卷的完整映射待验证。[中国医院协会信息专业委员会发布的院方案例，2026](https://www.chima.org.cn/Html/News/Articles/17897.html)

#### 福建中医药大学附属人民医院｜选用锐捷乐享 3.0

- **看多深、关联多远**。对临床系统开展 7×24 小时使用者视角探测，例如识别 PACS 响应延迟或 LIS 接口超时。由端口数据构建资产互访关系，按变化更新业务架构图，并结合业务、资源和历史告警辅助界定责任。医院信息管理人员披露，移动查房早高峰卡顿一度跨网络、服务器和应用等团队排查近一个月，接入跨链路观测后定位到服务器 TCP 连接未释放。此案例验证了跨厂商定界，尚未公开后端存储设备驱动、物理卷到临床系统的映射或统一实体 ID。[锐捷具名客户案例](https://www.ruijie.com.cn/al/yl/931552/) · [院方人员在厂商活动的案例披露](https://finance.sina.com.cn/roll/2026-03-24/doc-inhsavws1661610.shtml)
- **管到哪、AI 做什么**。AI 汇总告警上下文并给出处置建议，提取日志异常片段，按自然语言生成和解释差异化设备命令。医院把资深工程师的经验固化为可复用流程。公开动作落在探测、定界和命令辅助，模型执行生产写操作的审批、回滚与恢复核验未披露。后勤、行政及医共体扩展属于院方规划。[锐捷具名客户案例](https://www.ruijie.com.cn/al/yl/931552/)

**服务台补充证据**。彭州市人民医院信息科自研工单系统自 2023 年上线，来电录音经语音识别自动建单，待处理工单由系统催办，值班人员派给技术人员，历史处置沉淀为维修知识库并供大模型问答。跨设备遥测与生产修复能力未披露。[中国医院协会信息专业委员会发布的院方申报案例](https://www.chima.org.cn/Html/News/Articles/16915.html)

**医疗对标重点**。用临床协议与 IT 资源的共同故障来验证关联范围，用院区资源操作与临床可用性判断控制边界。监测能识别传输或访问异常，AI 能帮助缩小排查范围，临床恢复还需验证患者登记、检查结果或影像调阅等对应业务链路。湛江中心人民医院的公开运维需求也将影像设备、DICOM 网关、存储、数据库、临床接口和故障恢复报告列为同一保障范围，该公告属于采购需求。[耶拿大学医院客户案例](https://www.paessler.com/company/casestudies/success-story-jena-university-hospital-and-prtg) · [北京积水潭医院案例](https://www.chima.org.cn/Html/News/Articles/17897.html) · [湛江中心人民医院信息科运维服务调研，2026](https://dr0759.cn/zxy/portal/article.action?articleId=402880829e2a8ce6019e9562f9b74e96&columnId=402881096699e32e016699e707f3003c)
