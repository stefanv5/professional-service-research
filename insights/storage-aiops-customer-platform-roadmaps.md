# 存储 AIOps 案例核查 · 哪些是同一系统的演进

[下载系统关系核查工作簿](./storage-aiops-customer-platform-roadmaps.xlsx)　·　[查看 53 条平台证据](./aiops-platform-sources/evidence.csv)

资料截至 2026 年 12 月 24 日。**原报告把部分同一客户的不同项目写成了一条升级路线。** 按原文的系统名称、团队、改造对象和承接表述复核后，九个主要客户中，只有三家能在具体范围内确认同一系统发生过改变。三家都没有提供完整的逐版发布记录。

**有直接承接证据的三段变化。** 工行软件开发中心把火警图升级为全域时空火警图。Meta 在 DrP 中改进诊断程序发布前的验证机制。长江证券在原有变更实施平台上扩展评估功能。三者分别代表系统升级、局部机制改进和平台功能扩展。[R16](https://www.cebnet.com.cn/20250707/102991589.html)、[R21](https://arxiv.org/pdf/2512.04250)、[C05](./storage-aiops-cases/05-cjsc.pdf)。

**其余六家不能当作一套系统逐代升级的证据。** 交行与中国移动有多个项目，Telefónica 有集团计划和下属用例，东南亚某银行披露的是一次验证，全球支付企业使用两种工具，福医二院的改造包含多种组件。AWS 有明确的产品更名和版本记录，单列为厂商对照。

### 系统关系核查表

只有原文明确指出升级、基于既有平台扩展、同一机制前后改变，或发布说明交代版本延续，才把材料连成一条线。相同客户、发布日先后、功能相似和接口协作都不足以证明版本关系。下文的存储服务建议属于分析判断。

| 客户或厂商 | 核查对象 | 关系 | 原文能确认什么 | 不能据此推断 | 出处 |
|---|---|---|---|---|---|
| 工商银行 | 火警图 → 全域时空火警图 | 同一系统升级 | 软件开发中心明确把后者列为前者的升级方案，告警可触发诊断树 | 扩展应急智能体仍属计划，不含数据中心其他项目 | [R16](https://www.cebnet.com.cn/20250707/102991589.html) |
| 工商银行 | XOps 门户、智能风险感知平台、火警图、数据中心智能体矩阵 | 多项材料并列 | 分别涉及统一入口、投产风险、故障处置与协作设想 | 未说明前一平台被后一平台继承、迁移或替换 | [R23](https://www.mpaypass.com.cn/news/202303/13131541.html)、[R03](https://www.mpaypass.com.cn/news/202410/17120222.html)、[R16](https://www.cebnet.com.cn/20250707/102991589.html)、[R17](https://finance.sina.com.cn/wm/2026-05-27/doc-inhzivfn0772581.shtml) |
| 交通银行 | 行级数据与配置管理、网络变更审核、DataMaster | 多项实践并列 | 行方说明数据和网络审核，华为披露联合项目架构 | 未证实共同发布、直接调用或版本继承。80% 限网络审核覆盖率 | [R01](https://www.fcc.com.cn/magazine/financial-computer-of-china/2506/13244.shtml)、[R02](https://e.huawei.com/cn/case-studies/solutions/storage/bank-of-communications) |
| 中国移动 | 广东 IP 回传、浙江无线接入及核心网 | 同一合作项目内不同场景 | TM Forum 记录移动与华为合作下的分省分工 | 广东修复时间降幅不能归给浙江传输网 | [R05](https://inform.tmforum.org/research-and-analysis/case-studies/china-mobile-achieves-level-4-an-in-network-operation-center-with-intelligent-agents) |
| 中国移动 | 浙江传输工作台与厂家运维中心 | 独立披露的联合项目 | 浙江移动、中兴、直真共同建设，多系统通过接口协作 | 诊断时间不等于恢复时间，无法确认沿用 R05 的平台 | [R06](https://www.zte.com.cn/china/solutions_latest/optical_network_cn/2025/_multi-agent_.html) |
| 中国移动 | 集团 L4 自智网络计划 | 集团路线 | 半年报确认 21 个场景，后续会议区分试点与推广 | 未见把全部场景映射到某套平台的清单 | [R18](https://www.jjckb.cn/20260623/b5fcdce8dbb64411a86251beac105c1b/c.html)、[R19](https://static.cninfo.com.cn/finalpage/2026-08-14/1225472195.PDF)、[R20](https://www.c114.com.cn/news/118/a1320675.html) |
| Telefónica | 西班牙 NetCheck 与集团 ANJ | 用例属于集团计划 | 集团明确列入两个 NetCheck 用例。技术文说明自动化检查和后续设想 | 集团平均等级及目标年份不属于 NetCheck 产品版本 | [R09](https://www.telefonica.com/en/communication-room/blog/netcheck-towards-more-autonomous-secure-ip-network/)、[R08](https://www.telefonica.com/en/wp-content/uploads/sites/5/2026/02/pr_telefonica_autonomous_networks-.pdf)、[R07](https://inform.tmforum.org/features-and-opinion/how-telef%C3%B3nica-plans-to-achieve-level-4-an-by-2030)、[R10](https://www.telefonica.com/en/wp-content/uploads/sites/5/2026/10/rdos26t3-eng.pdf) |
| Meta | DrP 诊断程序发布测试 | 同一平台局部演进 | 论文明确交代手工联调的缺陷和新增合入前历史回归检查 | 只能确认测试机制演进，不能给出整个平台的逐版历史 | [R21](https://arxiv.org/pdf/2512.04250)、[R11](https://engineering.fb.com/2025/12/19/data-infrastructure/drp-metas-root-cause-analysis-platform-at-scale/) |
| 东南亚某商业银行 | Castrel AI 与银行网络团队 | 一次验证 | 智能体建议优先路径，银行抓包确认 | 这是一个故障的处置顺序。推广预估不属于实绩 | [R04](https://cloudwise.com/cn/about/news/407.html) |
| 长江证券 | 原有变更实施平台 | 同一平台功能扩展 | 原文明示依托原平台扩展比对、测试和报告 | 限核心交易软件。未列全部智能体模块的逐版上线日期 | [C05](./storage-aiops-cases/05-cjsc.pdf) |
| 全球支付企业 | Virtana Platform 与 Storage Load Testing | 同客不同工具 | 一个做生产排查，另一个做投产前负载测试 | 无前后版本或由前一事件触发后一投资的依据 | [C02](./storage-aiops-cases/02-virtana.pdf) |
| 福医二院 | 网络改造、双活和 DME | 同一工程不同组件 | 访问网络、站点保护和诊断分别改变不同环节 | 切换提速不能记到 DME。三中心预留并非自动化版本路标 | [C03](./storage-aiops-cases/03-fujian.pdf) |
| AWS | DevOps Agent → Ops Agent | 同一产品发布记录 | 更新日志明确更名及既有配置延续，发布与预览分别标注 | 厂商产品演进，不代表某家客户按此升级 | [R22](https://aws.amazon.com/about-aws/whats-new/2025/12/devops-agent-preview-frontier-agent-operational-excellence/)、[R12](https://aws.amazon.com/about-aws/whats-new/2026/03/aws-devops-agent-generally-available/)、[R13](https://docs.aws.amazon.com/devopsagent/latest/userguide/whats-new.html)、[R14](https://docs.aws.amazon.com/devopsagent/latest/userguide/production-operations-mitigation-plans-index.html) |
| ServiceNow | Zurich 风险问答 | 单版能力 | 手册说明问卷答案生成和人员复核 | 未证明后续存储执行路线 | [R15](https://www.servicenow.com/docs/r/zurich/it-service-management/now-assist-for-it-service-management-itsm/generate-change-risk-assessment-answers-now-assist.html?contentId=d8Pu_PtWcCTlV9ltdKLkEg) |

<a name="customer-1"></a>

## 01　工商银行 · 可确认的升级只限火警图这一支

**同一系统的变化。** 软件开发中心原来使用不同工具查看交易链路和资源状态。当班人员需要判断故障只影响一个节点，还是已经波及一个业务单元或园区。火警图将这些判断组织到同一场景中。

[2025 年火警图实践](https://www.cebnet.com.cn/20250707/102991589.html)把这一过程讲得最完整。原来的全息监控能沿交易调用链找问题，云医平台能沿资源关系往下查。火警图把它们放进同一业务场景，人员可以一键执行预设检查。原文第二部分明确将全域时空火警图称为原火警图的升级方案。升级到全域时空火警图后，告警可触发诊断树，系统先判断故障范围，再向值班人员给出处置建议。

```text
异常交易或告警
    ├─ 沿应用调用链查上下游，比较同一服务不同节点
    └─ 沿部署关系查容器、资源与园区
                   ↓
       诊断树判断局部异常还是大范围故障
                   ↓
       值班人员结合建议决定隔离、扩容或切换园区
```

截至 2025 年 3 月，50 多个高敏应用的核心场景接入火警图，累计协助发现 20 余次生产问题。这说明工具已经用于值班。它没有给出全部事故数，也没有给出自动处置成功率。

**这条线的公开下一步。** 同一篇文章提出将隔离、扩容、切换园区等应急模式向智能体推进。文章没有公布自主决策权限或交付日期。

**另外三项不能接到火警图的前后。** [R23](https://www.mpaypass.com.cn/news/202303/13131541.html) 回顾行内 XOps 建设和 AIOps 门户。[R03](https://www.mpaypass.com.cn/news/202410/17120222.html) 讨论智能风险感知平台如何比较投产前后的指标和配置。[R17](https://finance.sina.com.cn/wm/2026-05-27/doc-inhzivfn0772581.shtml) 是数据中心总经理 2026 年提出的一个领域智能体协调多个专业智能体的设想。未找到三者与火警图之间的迁移、替换或版本说明。

**存储服务怎么接。** 如果行方已具备切换入口，先交付一项切换前判断。在演练中核对复制进度是否满足恢复点要求、目标主机能否访问卷、共享卷是否遗漏。把每个阻断原因和证据返回原入口。拿原流程漏检的风险与新增误拦次数一起验收。这个建议不预设工行使用 DME。

<a name="customer-2"></a>

## 02　交通银行 · 行级运维建设与 DataMaster 联合项目分别披露

**行方披露的范围。** [交行数据中心总经理孙磊在 2025 年 6 月的文章](https://www.fcc.com.cn/magazine/financial-computer-of-china/2506/13244.shtml)介绍了交易、指标、日志、告警、资源、流程、链路七类数据和配置管理数据库。这样做能让不同团队围绕同一业务和时段调查问题。面对多厂商资料和大量历史故障，值班人员还需要找出适用的版本、判断适用条件并追到出处，因此行方规划了专家知识库。

这篇文章还披露了两个不同环节。网络变更 AI 审核覆盖率已超过 80%，反映的是有多少网络变更进入审核。工单助手预计提高约 20% 的工作效率，属于方案预估。二者都不能说明存储故障定位得有多准。

**联合项目单独披露的范围。** [华为披露的 DataMaster 项目](https://e.huawei.com/cn/case-studies/solutions/storage/bank-of-communications)举的例子是分析虚拟机 CPU 性能异常。智能体理解问题后拆分任务，调用接口取数，汇总分析并提出建议。对于常见故障走规则匹配，遇到复杂异常则综合日志、统计特征和知识图谱。这里的专业价值在于识别异常究竟发生在哪一段，不能因为由存储智能体接单就先认定阵列有问题。

**两份材料的连接点仅能确定到交行数据中心。** 行方文章没有把网络审核列作 DataMaster 的前一版，厂商案例也没有说明联合项目替换了行级平台。缺少接口清单和架构说明，连两套流程是否直接互调也要留待核实。

DataMaster 联合项目披露单轮问答准确率超过 90%，多轮对话理解融合度达到 85% 以上，并能在分钟级锁定异常线索。问答、线索和最终根因是三个不同的验收点。行方把能独立判断和处理问题的数字员工列为发展方向，尚未公布存储自主变更时间表。

**存储服务怎么接。** 先验证行方原平台能否区分主机排队、单条路径异常和阵列争用。DME 侧返回当时的主机到卷映射、两条路径的对照、卷响应及共同负载，明确列出相反证据。在同一批已裁定事件上比较两个结果，首选根因多判对多少次，原本属于其他专业的问题少错派多少次。

<a name="customer-3"></a>

## 03　中国移动 · 两组省级实践和一条集团路线

**先分清合作范围。** R05 研究中国移动与华为的协作，R06 披露浙江移动、中兴通讯和直真科技的传输网项目。两份材料都提到浙江，前者在浙江讨论无线接入与核心网，后者讨论传输网。两者的系统接口、版本和部署关系未公开。

**中国移动与华为的分省试点。** [TM Forum 的中国移动案例](https://inform.tmforum.org/research-and-analysis/case-studies/china-mobile-achieves-level-4-an-in-network-operation-center-with-intelligent-agents)记录，2023 年广东仅 IP 回传故障每月约有 3 万张工单，后台专家每单平均投入约 45 分钟。专家还要与现场人员协同。集团与合作伙伴在广东选择 IP 回传和家庭宽带，在浙江选择无线接入和核心网，分别验证岗位助手和场景智能体。广东 IP 回传故障平均修复时间下降 25%。这个结果对应的是整个修复过程。

**浙江传输网联合项目。** [中兴通讯对浙江移动、直真科技联合项目的介绍](https://www.zte.com.cn/china/solutions_latest/optical_network_cn/2025/_multi-agent_.html)显示，移动侧工作台负责识别问题、拆解任务和汇总结果。各厂家运维系统在自己熟悉的设备范围内诊断并提出方案。这样，工作台无需为每家设备重写全部排障步骤。

```text
传输工作台制定任务 → 厂家系统判断单域根因 → 工作台汇总并选择抢通方案
                                            ├─ 流量拥塞等软故障 → 人员决定，接口执行
                                            └─ 断纤 → 现场人员按方案处理
                                                          ↓
                                                       恢复验证
```

R06 披露传输网诊断时间从平均 30 分钟以上缩短至 5 分钟以内。R05 的 25% 统计广东 IP 回传故障修复时间的变化。网络、计时终点和指标单位均不同，不能串成同一系统升级前后的收益。

**另看集团建设计划。** [R18](https://www.jjckb.cn/20260623/b5fcdce8dbb64411a86251beac105c1b/c.html) 回顾 2019–2020 年的分级和架构设计、2021–2024 年的单项能力建设，以及 2025 年起按场景推广。以下数字统计集团场景。未找到场景与各厂家平台版本逐项对应的清单。

| 披露时间 | 进展或目标 | 能确认的范围 |
|---|---|---|
| [2026 年半年报，第 8 页](https://static.cninfo.com.cn/finalpage/2026-08-14/1225472195.PDF) | 21 个高价值场景具备 L4 能力 | 公司披露的能力进展 |
| [2026 年 11 月大会报道](https://www.c114.com.cn/news/118/a1320675.html) | 21 个已推广，另 17 个实现试点突破 | 17 个仍按试点记录 |
| [当年大会目标](https://www.c114.com.cn/news/118/a1320675.html)与[较早白皮书的媒体转述](https://www.jjckb.cn/20260623/b5fcdce8dbb64411a86251beac105c1b/c.html) | 2026 年底推动 38 个场景达到 L4，早期规划提出 2027 年 38 个场景全网覆盖 | 两项目标的完成条件不同，未见 38 个全网完成的验收公告 |

**存储服务怎么接。** 把上述分工移到存储时，可先选一类路径异常。客户工作台给出业务、主机和时间窗，DME 与其他厂家工具分别返回对象、证据、建议和可执行动作，客户保留跨域调度权。第二个省或站点复用同一组故障样本和判定规则，记录新增接口数量、适配人天与误判变化。由此判断是在复制同一项服务，还是又开发了一套系统。

<a name="customer-4"></a>

## 04　Telefónica · NetCheck 是集团计划中的用例，集团目标不属于产品版本

**集团要解决的是不同国家能否用同一种方式判断自动化进度。** Telefónica 在 2021 年启动 ANJ 自智网络计划。集团统一架构、评价方法和工具方向，各国团队围绕本地业务改造流程。[集团负责人访谈](https://inform.tmforum.org/features-and-opinion/how-telef%C3%B3nica-plans-to-achieve-level-4-an-by-2030)同时给出整体等级和具体用例数，这让人既能看到个别任务已经做到哪一步，也能判断整个组织离目标还有多远。

**西班牙的 NetCheck 解释了一个用例为什么能走得更远。** 软件升级或迁移前后，不同团队原来使用不同工具检查路由器和网络。谁应该叫停下一批操作，很大程度上取决于现场人员怎样解读结果。西班牙团队[自研 NetCheck](https://www.telefonica.com/en/communication-room/blog/netcheck-towards-more-autonomous-secure-ip-network/)，把设备健康和网络状态整理成可重复的检查项，保存操作前后的状态，比较差异并按严重程度分组，用聚类辅助判断是否继续。

这里真正发生变化的是**平台开始参与下一步的决定**。2025 年 12 月的技术文章仍将业务影响检查列作后续能力。集团在 2026 年 2 月发布的清单第 7、8 项列出两个 NetCheck 用例，这能确认归属关系。公布清单的日期不能用作软件升级时间。二者可以同时成立，特定任务已达到集团评估要求，并不意味着所有业务验证都已完成。

| 里程碑 | 对这条路线意味着什么 |
|---|---|
| [2025 年中评估及 12 月访谈](https://inform.tmforum.org/features-and-opinion/how-telef%C3%B3nica-plans-to-achieve-level-4-an-by-2030) | 集团平均等级 3.05，采访披露已有 9 个 L4 用例。局部任务领先于整体 |
| [2025 年底进度，2026 年 2 月公布](https://www.telefonica.com/en/wp-content/uploads/sites/5/2026/02/pr_telefonica_autonomous_networks-.pdf) | 西班牙、巴西和德国已有 12 个 L4 用例投运，包含上述 NetCheck 用例。9 和 12 是不同时间点 |
| [2026 年第三季度报告，第 6 页](https://www.telefonica.com/en/wp-content/uploads/sites/5/2026/10/rdos26t3-eng.pdf) | 继续推进面向服务的运营、多智能体协作和有约束的自动处置 |
| [2028、2030 年集团目标](https://www.telefonica.com/en/wp-content/uploads/sites/5/2026/02/pr_telefonica_autonomous_networks-.pdf) | 平均等级分别达到 3.75 和 4。只用于理解运营商规划，不给存储产品套用该评级 |

**存储服务怎么接。** 把 NetCheck 的前后比较拆到阵列、主机和业务三个层面。以共享限速策略为例，先核实受影响成员，再比对主机路径和各卷时延，最后看业务错误率。配置已生效但其他卷明显恶化时，平台应停止下一批并说明原因。要验证的是能否拦住这种表面成功的变更，并核对脚本执行结果。

<a name="customer-5"></a>

## 05　Meta · DrP 同一平台内的测试机制改进

**专家先把排查顺序写成程序。** 各团队都在做时间序列比较、异常识别和故障范围判断，真正不同的是该查什么对象、怎样排除另一种可能。Meta 的 [DrP 平台](https://engineering.fb.com/2025/12/19/data-infrastructure/drp-metas-root-cause-analysis-platform-at-scale/)提供通用分析工具，各专业团队把调查步骤写成可调用的程序。告警到达时自动触发，值班人员在原事件里查看依据，必要时再创建修复任务。

**能够确认先后关系的是诊断程序的测试方法。** [团队论文第 3、8 页](https://arxiv.org/pdf/2512.04250)披露，早期靠开发者手工联调，遗漏测试会让问题进入生产环境。后来团队保留既往分析的输入和输出。诊断程序修改后，默认使用过去 30 天的数据检验，发现由这次修改引起的错误就阻止合入。

2025 年团队披露已有 2,000 多个诊断程序，超过 300 个团队使用，每天约 5 万次分析。一次事件可触发多次分析。文中报告的修复时间降幅跨度为 20%–80%，不能取中点作为存储项目收益。团队的下一步是让专家更容易编写和运行程序，扩大自动调查范围，未公布交付日期。

**存储服务怎么接。** 可复制的交付物应同时包含诊断程序、必要数据、已确认的故障样本和本应排除的相似故障。新版本先查旧问题有没有判错，再用未参与开发的故障和另一站点的真实拓扑检查新问题。旧样本可以发现退步，不能证明新站点一定有效。

<a name="customer-6"></a>

## 06　东南亚某商业银行 · 一次概念验证中的人机分工

[云智慧 2026 年 11 月发布的项目材料](https://cloudwise.com/cn/about/news/407.html)描述了一家要求本地推理的银行。银行已经有告警、日志和指标，采购时关心的是能否沿用这些数据，缩小排查范围并说明判断依据。银行引入 Castrel AI 参与验证，华为昇腾提供本地算力。

一次内部支付系统故障最能说明双方如何配合。智能体把流量波动、应用重启、网络连通和资源瓶颈放在同一时间线上核查，建议优先检查一条网络路径。银行网络团队随后抓包并检查设备，才确认最终原因。案例能支持的进展是中标和概念验证通过。项目组将关键故障平均恢复时间从 180–240 分钟降至 100–140 分钟列为推广预估，尚未披露长期实绩或下一版时间。

**存储服务怎么接。** 若第三方已经指出可疑路径，存储程序要能继续回答具体是哪个端口、哪条路径、哪些卷出现了异常，以及正常路径为什么不受影响。首选路径是否正确、最终根因是否确认应分别计分。该银行没有披露使用 DME。

<a name="customer-7"></a>

## 07　长江证券 · 原有变更实施平台扩展了评估功能

[长江证券实践，第 3–5 页](./storage-aiops-cases/05-cjsc.pdf)给出了升级周期的构成。核心交易软件一次升级约需 2–3 周，变更评估占用超过 70% 的时间。最耗时间的工作在执行之前，团队要理解修改说明、找出受影响模块，并决定重测哪些业务。

**原文第 3 页明确说明了平台承接关系。** 团队按子系统、程序和代码拆分变更点，在已有实施平台上贯通需求确认、差异比对、测试和报告。同一篇文章还描述了如何利用模块、接口和函数依赖，用智能体分析修改说明、识别影响、设计测试用例并汇总结果。原文披露变更实施周期缩短约三分之一，测试全流程耗时减少 70%。一个衡量整次变更，一个只衡量测试。

原文没有逐一列出各模块的发布时间。对于下一步，团队提出对规则实施版本管理，收集反馈评估效果，明确人和智能体的职责，并把代码、文档和日志联系起来。这里有明确方向，未给出各项完成年份。

**存储服务怎么接。** 将“修改说明到测试用例”的方法用于存储变更。把待改策略展开到卷、主机组和业务，自动列出可能被连带改变的访问权限及需要重测的负载。让客户复核是否漏掉对象、遗漏验证项和额外耗费多少时间。软件升级的百分比不能直接写进存储报价。

<a name="customer-8"></a>

## 08　全球支付企业 · 生产排查与升级前测试使用不同工具

[支付企业案例，第 2–3 页](./storage-aiops-cases/02-virtana.pdf)里，运维团队过去缺少从服务器到存储网络的完整视图，出现问题时多个供应商各看一段。部分问题数天后才找到原因。Virtana 的专业服务人员协助部署，并使用生产数据现场培训团队，让他们可以自行追查跨域问题。

**Virtana Platform 用于生产排查。** 在一次夜间批处理变慢事件中，团队发现某客户短时间集中提交了大量数据。调整提交方式后问题解决。这个结果改变了处理动作，团队有依据先改负载，无需仅凭等待时间就把问题归到阵列。

**Storage Load Testing 用于部署前验证。** 案例第 2 页另列这一工具，说明同一企业在重大升级前测试固件并比较候选平台。原文支持两种用途并存，没有披露其中一种工具升级为另一种，也没有说明夜间批处理事件促成了测试项目。

**存储服务怎么接。** 先交付一套能解释集中提交和共享资源争用的诊断方法，再把已确认的负载特征转成升级前测试。让客户自己的工程师在第二个站点独立复测，分别核对批任务完成时间、其他在线业务时延和供应商交接次数。这个案例证实专业服务参与，未拆出其单独价格或收益。

<a name="customer-9"></a>

## 09　福医二院 · 一次基础设施改造中的不同组件

[华为披露的福医二院案例，第 3 页](./storage-aiops-cases/03-fujian.pdf)把架构和运维问题放在了同一处。随着影像、电子病历增长和新院区筹备，医院既要保证高峰访问，又要缩短故障切换时间。材料称旧架构的备用站点平时闲置，故障切换需 30 分钟以上。

改造把访问网络升级为 NoF+，通过双活存储进行实时双写，同时部署 DME。三项投资分别改变访问路径、站点保护和问题定位。**其中能直接说明智能诊断价值的是一次时延事件**。华为称 DME 几分钟内将问题指向网络链路波动并生成修复方案。材料没有说平台自主执行了修复，也没给出全部事件的命中率。

没有 DME 新旧版本的对照，故障切换时间也不能作为 DME 升级成效。扩展到三数据中心是架构预留方向。现有材料没有确认三中心已全面投运，也没有公布跨院区智能调度的版本计划。

**存储服务怎么接。** 对确有扩院区计划的客户，可以把已有链路异常作为验收起点。增加站点后分别验证单路径波动、站点切换和阵列拥塞能否被正确区分。评价时把定位耗时、切换耗时与临床系统实际恢复时间分开，才知道改进来自哪一环。

<a name="customer-10"></a>

## 10　其他五家客户 · 采购、部署与现场处置记录

下面五项资料能说明某个决策或动作。未披露前后版本时，保留已经能够复核的事实和下一项应查的证据。

| 客户 | 从起点到已知结果 | 还不能下什么结论 |
|---|---|---|
| 苏州九院 | [招标](https://www.ccgp.gov.cn/cggg/dfgg/gkzb/202511/t20251120_25732860.htm)提出医疗和影像数据在线迁移，失败后 30 分钟内回滚。[中标公告](./storage-aiops-cases/07-suzhou-award.pdf)确认项目成交 | 公告没有给出回滚演练记录，也不能证明 AI 自动完成回滚 |
| 阜新市中心医院 | [招标转载](./storage-aiops-cases/08-fuxin-copy.pdf)从既有虚拟化和数据库环境出发，要求在扩容、换盘和重划资源池时兼顾在线迁移与应急退回 | 只有需求，缺少验收及后续运维记录 |
| 北京大学第一医院 | [厂商案例](https://www.h3c.com/cn/d_202604/2797390_30008_0.htm)描述训练与临床推理如何共享算力，灵犀使能平台与 GPU、RoCE 和分布式存储共同部署 | 这是算力和应用调度实践，未给出存储自主诊断结果 |
| 某 800P 智算中心 | [厂商访谈](https://www.h3c.com/cn/d_202606/2862142_30008_0.htm)称团队从大量告警中识别出高风险光模块，提前携备件到场，模块随后接近断连 | 单次预警改变了派工时点，缺少整体误报和避免停机统计 |
| 嵩山实验室 | [采购合同公告](https://shangqiu.zfcg.henan.gov.cn/henan/content?infoId=2041534)分别列出灵犀使能平台、存储和其他智能体软件 | 分项采购不能证明系统已打通，也没有独立的存储运维服务报价 |

<a name="customer-11"></a>

## 11　第三方产品怎样接入客户流程

下文只追踪第三方厂商产品。AWS 官网上有明确的更名说明，既有工作空间、集成和配置保留。可核对同一产品的发布历史，未据此认定任何前述客户实际采用或升级了它。[IDC 多机构研究](./storage-aiops-cases/01-idc.pdf)和 [Pure1 产品说明](./storage-aiops-cases/09-pure1.pdf)亦仅作能力对照。

### AWS 从调查走到分阶段执行，权限怎样变化

AWS 的版本记录同时反映了两个变化。**执行权限**从调查后交给人处理，扩展到在授权范围内逐阶段操作。**质量控制**从单次调查的结论，扩展到对已完成的调查做抽样复核。

| 时间 | 同一产品新增或调整了什么 | 权限或成熟度 |
|---|---|---|
| [2025-12-02](https://aws.amazon.com/about-aws/whats-new/2025/12/devops-agent-preview-frontier-agent-operational-excellence/) | DevOps Agent 预览，关联运行数据、代码和部署记录分析故障 | 自动调查并指导人员处理 |
| [2026-03-31](https://aws.amazon.com/about-aws/whats-new/2026/03/aws-devops-agent-generally-available/) | 正式发布，扩大到本地和其他云的应用调查，支持自定义技能 | 扩大可调查范围 |
| [2026-11-16、11-22](https://docs.aws.amazon.com/devopsagent/latest/userguide/whats-new.html) | 可按工单解决或调查完成 7 天后等条件自动抽样复核。预览时抽样比例可设为 1%–10% | 日志说明正式可用后可提高比例，未列明日期。复核不代表自动修改生产规则 |
| [2026-11-17](https://docs.aws.amazon.com/devopsagent/latest/userguide/whats-new.html) | 增加部署前的代码变更风险评审 | 预览，范围是代码变更 |
| [2026-12-02](https://docs.aws.amazon.com/devopsagent/latest/userguide/whats-new.html) | 更名为 Ops Agent，增加网络专业智能体预览，并支持在对话里按阶段运行事件处置计划 | [每阶段先获批，前检与后验分开](https://docs.aws.amazon.com/devopsagent/latest/userguide/production-operations-mitigation-plans-index.html)。范围外的动作由人完成 |

ServiceNow 的[版本手册](https://www.servicenow.com/docs/r/zurich/it-service-management/now-assist-for-it-service-management-itsm/generate-change-risk-assessment-answers-now-assist.html?contentId=d8Pu_PtWcCTlV9ltdKLkEg)提供了另一种分工。它能从变更单、关联记录和政策中生成风险问卷的答案与理由，交给人员修改。只凭这份手册无法画出它下一版的存储能力。云智慧披露的银行试点同样只说明验证结果及预估收益。两者都不列作定年路线图。

<a name="customer-12"></a>

## 12　DME 专业服务建议，独立于客户既有路线

**先看客户把哪一步留给了人。** 工行与交行的材料显示，已有平台也需要可复核的专业判断。浙江移动展示了客户统一调度、厂家分域诊断的分工。NetCheck 与长江证券说明，变更是否值得自动化，要看系统能否在正确的一步发现影响并停下来。全球支付企业与 Meta 的做法则给出了复用标准，客户团队换站点或换版本后还要能自己验证。

以下是基于案例的设计建议。DME 的已知范围依据[2026 年 3 月软件资料第 1、4 页](./aiops-dme-20261222/source-notes/华为iMaster%20DME%20Data%20Sheet-软件-202603_CN.pdf)及[产品页](https://e.huawei.com/cn/products/storage/data-management/data-management-engine)。资料明确描述 FC-SAN 性能诊断、NAS 多客户端争用分析、预测和部分资源发放能力。性能智能诊断有华为存储范围限制。官网提及负载仿真，仍须确认实际版本对具体策略和对象的支持。

```text
客户已有平台    交易与应用指标、服务依赖、工单审批、跨域调度、业务验收
                       │ 任务、范围、时间窗、允许动作        ↑ 结果与依据
                       ↓                                    │
专业服务交付    业务对象到卷的映射、诊断程序、风险判断、停批与补救规则
                       │                                    ↑
领域工具        DME / DataMaster   主机与多路径工具   SAN 工具   其他厂商接口
                       │
现场事实        卷、策略组、主机映射、端口、路径、实际配置与负载
```

- **行内自建平台较强。** 优先交付可被客户调用的诊断程序和变更检查项。沿用客户现有工单号、审批角色和业务验收，不要求客户再维护一套总控平台。
- **已有第三方智能运维平台。** 对方负责跨域排查时，DME 返回具体对象和证据。双方先约定谁给出最终根因、谁有写权限、谁负责回读。相同动作只能由一个执行方发起。
- **已有 DME、缺少统一调度。** 先在支持范围内完成一个存储任务。客户现有审批流程可以保留。缺少应用侧数据时，只交付存储侧检查结论。

与[新华三灵犀运维智能体](https://www.h3c.com/cn/Products_And_Solution/LinSeer/Linseer_OPsAgent/)对照时，双方都应回答同一个问题。客户发来一笔带业务对象和授权范围的真实任务，系统能否返回具体对象、证据、风险及执行后的实际差异。能编排多个智能体，不能单独证明这项任务已完成。

### 两项服务怎样从第一个任务复制到第二站

以下顺序是建议，案例中的企业没有联合发布这条路线。按验收结果推进，分别决定哪类诊断和哪类变更可扩大范围。

| 阶段 | 跨域故障诊断 | 智能变更 | 进入下一阶段的依据 |
|---|---|---|---|
| 1. 先确认判断有增量 | 用已结案故障或受控测试，对比原平台与加上存储专业分析后的首选根因 | 解析变更意图，核对参数和依赖，列出新增、移除、共享及无法确认的对象 | 在同一批样本上写明新增判对、原先正确但新增误判、无法判断分别有多少。保留已能解决的原流程 |
| 2. 接进客户任务 | 把可复核的根因候选、支持与反对证据送回原工单 | 预测影响、比较方案，生成分批计划、验证条件与恢复步骤，由客户批准 | 客户可独立复查结论。影响对象不明、权限不足或执行前状态变化时能暂停 |
| 3. 对可逆动作分批执行 | 处置后复核最初的异常是否消失，判断候选根因是否得到支持 | 先执行一批，按新证据继续、缩批、停止或恢复。报告记录每批实际差异和业务结果 | 受控测试覆盖超时已生效、部分失败、并发修改和业务恶化。对未获授权或无法撤销的动作转人工 |
| 4. 换站点验证复制成本 | 新站点更换查询接口和对象映射，保留诊断逻辑与样本 | 更换设备动作、审批流程和业务指标，复用检查、停批及补救规则 | 记录第二站新增开发人天、直接复用的用例、必须重写的判断和回归结果，再决定是否标准化报价 |

### 诊断服务怎样验收

以“主机访问同一卷时延上升”为验收设计，不指称任何案例客户发生过这起故障。客户平台提供受影响主机和时段。诊断程序对照两条路径、交换端口异常、阵列卷响应和同池其他负载。只有一条路径出现重试且阵列侧平稳时，应优先定位到路径，再由端口或主机证据确认具体原因。若两条路径同时恶化且多个卷出现后端等待，就要重新排查共享资源。证据冲突时明确保留哪些候选。

交付给客户的是能再次运行的诊断程序、配套故障样本和每次判断依据。用全部可裁定案例计算首选根因命中率，未给结论的案例单列且不算命中。再看误把其他域归为存储的比例、到确认根因的中位时间和最长一批事件的耗时。业务恢复时间单独统计，避免把换件等待归为诊断延迟。

### 变更服务怎样把自适应做实

以“只降低一个卷的吞吐上限”为验收设计。共享上限的机制可参考 [ONTAP 文档](https://docs.netapp.com/us-en/ontap/performance-admin/guarantee-throughput-qos-task.html)，具体操作需依据目标阵列的实际语义。

1. **执行前识别影响。** 工单只写了卷 B，现网却显示 A、B、C 共用策略。系统应指出直接改组会影响另外两个卷。建议给 B 单列策略时，还要计算拆组后的总上限，判断会不会挤占其他业务。
2. **按实测调整下一批。** 对多组同类申请，先执行获批的小批次。比较目标卷是否达到限制、其他卷的高分位时延和业务错误率是否仍在约定范围。实际影响大于预测时重新估计下一批规模，超出授权或业务界限就停。保留预测值、实测值和调整原因。
3. **失败先核对状态。** 接口超时先查实际配置。只撤销本次已生效且可逆的差异。若别人已改过策略或恢复会影响新增业务，停止自动恢复并交给授权人。状态记录本身不能恢复已经写入或删除的数据。
4. **报告回答客户是否获益。** 列明原申请、实际影响对象、被拦截的问题、变更前后业务指标、已恢复项和未解决项。对照同类型历史变更，统计漏掉的高风险变更、误拦的正常变更、非目标业务受损次数和恢复耗时。不同变更类型分开计算。

**建议优先交付诊断程序和共享策略变更前检查。** 两者共用同一套对象关系和性能证据，前期均可在不开放生产写权限时验证专业判断的价值。若现有平台已经给出同样准确的结论，就只补证据缺失或恢复困难的环节。若第二个站点仍需重写主要判断逻辑，应按定制项目评估成本。

<a name="customer-13"></a>

## 13　原文与数据索引

编号 R01–R23 对应下表。新增的客户叙述还直接引用了配套案例中的[长江证券](./storage-aiops-cases/05-cjsc.pdf)、[全球支付企业](./storage-aiops-cases/02-virtana.pdf)、[福医二院](./storage-aiops-cases/03-fujian.pdf)、[苏州九院](./storage-aiops-cases/07-suzhou-award.pdf)和[阜新市中心医院](./storage-aiops-cases/08-fuxin-copy.pdf)。S03、S14、S15 见工作簿的「来源索引」表。

[数据与路标表](./aiops-platform-sources/evidence.csv)中的 R01–R23 对应下表。原站访问可能需要登录。

| 编号 | 来源 | 时间或版本 | 原文位置 | 阅读 |
|---|---|---|---|---|
| 01 | 交通银行 · 孙磊，《中国金融电脑》 | 2025-06 | 第二部分 AI for DC | [在线原文](https://www.fcc.com.cn/magazine/financial-computer-of-china/2506/13244.shtml) |
| 02 | 华为 · 交通银行与 DataMaster | 2025 项目 | 双路径诊断、多智能体架构 | [在线原文](https://e.huawei.com/cn/case-studies/solutions/storage/bank-of-communications) |
| 03 | 移动支付网 · 工商银行智能运维体系建设 | 2024-10-17 | 图 3 至图 5 | [在线原文](https://www.mpaypass.com.cn/news/202410/17120222.html) |
| 04 | 云智慧 · 东南亚银行 Castrel AI 项目 | 2026-11-30 | 支付系统故障分析和项目预估 | [在线原文](https://cloudwise.com/cn/about/news/407.html) |
| 05 | TM Forum · China Mobile 智能运营中心 | 2025-09-03 | Key results，Guangdong Mobile | [在线原文](https://inform.tmforum.org/research-and-analysis/case-studies/china-mobile-achieves-level-4-an-in-network-operation-center-with-intelligent-agents) |
| 06 | 中兴通讯 · 浙江移动传输网多层智能体 | 2025-08-20 | 工作台与厂家 OMC 分工、故障诊断阶段 | [在线原文](https://www.zte.com.cn/china/solutions_latest/optical_network_cn/2025/_multi-agent_.html) |
| 07 | TM Forum · Telefónica 路标访谈 | 2025-12-04 | 年中评估、Global AI COE | [在线原文](https://inform.tmforum.org/features-and-opinion/how-telef%C3%B3nica-plans-to-achieve-level-4-an-by-2030) |
| 08 | Telefónica · ANJ 里程碑 | 2026-02-18 | PDF 第 1–2 页 | [在线原文](https://www.telefonica.com/en/wp-content/uploads/sites/5/2026/02/pr_telefonica_autonomous_networks-.pdf) |
| 09 | Telefónica · NetCheck | 2025-12-22 | Sanity Check、Network Check、Service Check | [在线原文](https://www.telefonica.com/en/communication-room/blog/netcheck-towards-more-autonomous-secure-ip-network/) |
| 10 | Telefónica · Q3 2026 Financial Results | 2026 年第三季度 | PDF 第 6 页，ANJ | [在线原文](https://www.telefonica.com/en/wp-content/uploads/sites/5/2026/10/rdos26t3-eng.pdf) |
| 11 | Meta Engineering · DrP | 2025-12-19 | Key components、What’s Next | [在线原文](https://engineering.fb.com/2025/12/19/data-infrastructure/drp-metas-root-cause-analysis-platform-at-scale/) |
| 12 | AWS · DevOps Agent 正式发布 | 2026-03-31 | 发布正文 | [在线原文](https://aws.amazon.com/about-aws/whats-new/2026/03/aws-devops-agent-generally-available/) |
| 13 | AWS Ops Agent 更新日志 | 2026-11 至 12 | 11 月 17 日、12 月 2 日 | [在线原文](https://docs.aws.amazon.com/devopsagent/latest/userguide/whats-new.html) |
| 14 | AWS Ops Agent · Mitigation plans | 滚动文档 | 处置计划组成与执行说明 | [在线原文](https://docs.aws.amazon.com/devopsagent/latest/userguide/production-operations-mitigation-plans-index.html) |
| 15 | ServiceNow Zurich · 生成变更风险评估答案 | 2026-07-10 | Generate change risk assessment answers | [在线原文](https://www.servicenow.com/docs/r/zurich/it-service-management/now-assist-for-it-service-management-itsm/generate-change-risk-assessment-answers-now-assist.html?contentId=d8Pu_PtWcCTlV9ltdKLkEg) |
| 16 | 工行金融科技研究院云计算实验室 · 火警图建设实践 | 2025-07-07 | 第一至三部分，图 3、图 4 及未来展望 | [在线原文](https://www.cebnet.com.cn/20250707/102991589.html) |
| 17 | 工商银行数据中心总经理王雍 · 智算数据中心建设与运营 | 2026-05-27 | 第二部分，数据驱动运维与智能体协同 | [在线原文](https://finance.sina.com.cn/wm/2026-05-27/doc-inhzivfn0772581.shtml) |
| 18 | 经济参考报 · 中国移动自智网络发展路径 | 2026-06-23 | 三阶段与白皮书年度目标 | [在线原文](https://www.jjckb.cn/20260623/b5fcdce8dbb64411a86251beac105c1b/c.html) |
| 19 | 中国移动有限公司 · 2026 年半年度报告 | 2026-08-14 披露 | PDF 第 8 页，自智网络 | [在线原文](https://static.cninfo.com.cn/finalpage/2026-08-14/1225472195.PDF) |
| 20 | C114 · 2026 移动网络大会报道 | 2026-11-06 | 三化、全网推广与试点目标 | [在线原文](https://www.c114.com.cn/news/118/a1320675.html) |
| 21 | Meta · DrP 技术论文 | 2025-12 | PDF 第 3 页、第 8 页，analyzers 和 backtesting | [在线原文](https://arxiv.org/pdf/2512.04250) |
| 22 | AWS · DevOps Agent 预览发布 | 2025-12-02 | 发布正文，调查及处置引导 | [在线原文](https://aws.amazon.com/about-aws/whats-new/2025/12/devops-agent-preview-frontier-agent-operational-excellence/) |
| 23 | 移动支付网 · 工商银行 XOps 建设与实践 | 2023-03-13 | 起步时间及第五部分 AIOps 实践 | [在线原文](https://www.mpaypass.com.cn/news/202303/13131541.html) |
