# 基础设施 AI 智能运维洞察

更新于 2026 年 12 月 11 日。以存储和数据保护为主线。平台能力对照覆盖金融、运营商、智能制造、互联网和医疗，后续章节展开行业业务链、市场与实施验证。

[近三年客户架构版](recent-architecture-evidence.md)按五个行业列出客户原图、发布日期、图解和存储运维证据。

<a id="platform"></a>

## 企业运维平台能力与 AIOps 现网对照

从生产承载、采集接入、资源关系、运行分析与授权控制看平台。对照金融、智能制造、运营商、互联网和医疗的具名样本，逐项核查能看多深、能关联多远、能管到哪，以及 AIOps 已经参与了什么、现场仍卡在哪里。

[查看平台架构与五行业能力对照](platform-capabilities.md)

<a id="overview"></a>

## 四个行业的痛点

| 行业 | 一句话结论 | 平台的复测终点 |
| --- | --- | --- |
| **金融** | **设备能切过去，钱和单的状态未必能对上。** 回执、成交和账务状态未知时，直接重放可能造成重复或漏记。 | 同一批交易、报文或订单达到约定终态，账务、成交回报或参与方核对通过。 [英格兰银行](https://www.bankofengland.co.uk/report/2023/rtgs-and-chaps-annual-report-2022-23) · [东京证券交易所](https://www.jpx.co.jp/english/corporate/news/news-releases/0060/b5b4pj000003r769-att/trading_system.pdf#page=1) |
| **运营商** | **网络恢复后，分散在网元、队列和数据库里的状态还要对齐。** 注册重试会继续冲击用户库，漏传数据会生成错账，路由数据失效会让呼叫无法送达。 | 按区域验证注册和通话，按批次验证账单和原始记录，按辖区验证接警送达。 [KDDI](https://www.kddi.com/english/important-news/20220729-01#a02) · [澳大利亚 ACMA](https://www.acma.gov.au/sites/default/files/2022-04/Investigation%20report%20-%20Telstra%20Corporation%20Limited%20-%20April%202022.PDF#page=4) · [美国 FCC](https://docs.fcc.gov/public/attachments/DOC-330012A1.pdf#page=9) |
| **智能制造** | **过了班次、用错版本或缺了质量记录，数据恢复了也无法开工或放行。** 运维要定位受影响的工厂、工位、工单和批次。 | 订单在班次内可供料，车间与检验依据同一授权版本，批次由质量部门核查后签批。 [丰田复盘](https://global.toyota/en/newsroom/corporate/39732568.html) · [波音供应商标准](https://www.boeingsuppliers.com/content/dam/boeing/boeingsuppliers/boeing-suppliers/becoming/quality/D6-51991_REV_O.pdf#page=7) · [FDA 对 LCC 的警告信](https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/lcc-ltd-688576-11212024) |
| **医疗** | **系统上线不代表临床任务完成。** 影像可能调不出、医嘱可能有未核对的旧记录、配血结果可能到不了血库。 | 临床端可读影像且收到报告，医嘱与药房及给药记录对齐，血库发出并由临床签收。 [Gateshead 事件恢复通告](https://www.gatesheadhealth.nhs.uk/news/gateshead-health-stands-down-the-critical-incident-following-the-it-system-disruption/) · [Ascension 财报说明](https://about.ascension.org/-/media/project/ascension/about/section-about/financials/2024/ascension-management-discussion-and-analysis-q4-fy24.pdf#page=3) · [NHS England](https://www.england.nhs.uk/london/2024/10/04/almost-all-services-back-on-track-after-cyber-attack-hit-south-east-london/) |

**技术落点。** 以业务对象为起点追到应用实例、访问路径和存储对象。平台将各层证据汇到同一工单，核验规则先判断状态、权限和一致性，AI 用来识别积压趋势、排序候选责任域和组织取证。执行后按原业务对象复测。这个流程可区分存储触发的故障、被其他故障拖累的数据层，以及恢复时依赖的存储路径。

**建议先验收一条业务流。** 选择可复现的维护容量、跨域定界或数据完整性问题，要求工具交付一条含原始证据、设备动作、回读和业务复测的完整记录。用相同样本对照现网规则，分别衡量定界时间、拒判、告警提前量和业务复测结果。

- [行业架构与业务流](#industry) · [金融](#finance) · [运营商](#telecom) · [智能制造](#manufacturing) · [医疗](#healthcare)
- [成熟方案、国内外厂商与托管](#market)
- [跨域架构、事件处置流程和验收](#delivery)

<a id="industry"></a>

## 行业架构与业务流

每个行业的图从三条业务流和业务完成点起步，紫线把应用、存储和验收信号连到中央平台，绿线将复测结果带回业务流。图中平台和接入是参考设计。正文中的事故、标准和现网披露各有来源，案例用于验证故障机制、业务影响和恢复条件。发生频率与方案收益需要现场样本。

<a id="finance"></a>

### 金融

**金融业务最难恢复的是可确认的交易结果。** 数据库连通和备库在线时，客户仍可能看到错误余额，支付仍可能停在待结算，券商也可能不知道一笔委托是否成交。先把这些结果分开，再从交易号、支付报文标识或订单序号追到具体数据库、数据卷、共享文件和主备路径。国内业务连续性指引第七十二条要求灾备切换和回切时核对、追补中断期间的重要业务数据并测试交易。邮储银行 2023 年报披露了真实场景切换演练及通过一体化运维管理平台进行多系统组合切换。 [《商业银行业务连续性监管指引》](https://fgw.sh.gov.cn/ys-hqjrfw-1.3.1.2/20240820/8351937cfd974abf9817bf4cc8163c70.html) · [邮储银行 2023 年报，第 82 页](https://www.psbc.com/cn/gyyc/tzzgx/gsgg/aggg/202403/P020240328716345110944.pdf#page=84)

![金融三条交易链与存储 AIOps 的处置和业务复测](figures/integrated-finance.svg)

| 关键业务流与痛点 | 公开现网和事故证据 | 参考处置与验收 |
|---|---|---|
| **柜面存取款必须在客户离柜前明确账务结果。** 渠道超时后可能处在已入账、待冲正或未提交的不同状态。核心账务的提交日志、数据卷和访问路径决定能否查明结果，单看磁盘利用率或渠道成功率无法区分写入缓慢、事务锁和真正的数据路径故障。 | 瑞穗银行披露，2021 年 8 月 20 日故障中，主数据库服务器先后遭遇主硬盘故障、冗余硬盘短时异常，随后自动和人工切换至备用数据库服务器均未成功，最终改由应急分中心恢复。日本金融厅确认各营业网点一度无法进行柜面交易。同年 2 月 28 日则是月末批处理令撤销信息索引超限，自动撤销失败后锁住客户信息文件，并波及 ATM 和网银，故障应查到应用对象和事务状态。 [瑞穗向 SEC 提交的事故说明，第 1、5 起](https://www.sec.gov/Archives/edgar/data/1335730/000119312521341017/d236634d6k.htm) · [日本金融厅行政处分](https://www.fsa.go.jp/en/news/2021/20211126.html) | 渠道按交易号上报超时、提交和冲正状态，数据库上报提交尾延迟、锁等待，存储与网络上报卷读写错误、主备路径。平台沿交易→服务实例→数据库→卷和路径合并事件，按同窗变更与拓扑证据排序。定位到批量挤占时限流，路径故障时按已演练预案切换。用受控存取款验证余额、凭证和账务流水一致，对结果未知交易逐笔核对。验收看渠道超时率、未知结果数、恢复期间账务差异数。 |
| **跨行大额支付过了结算时限，补好网关也可能错过参与方的资金安排。** 网关接受报文、支付进入队列和最终结算是三个阶段。网关数据库损坏会阻断报文交换，复制滞后为零也无法证明备库的数据可用。 | 2023 年 8 月 14 日，英格兰银行查出第三方软件缺陷触发支付网关数据库损坏，两个站点均受影响，第一次恢复仍有损坏，第二次从更早备份成功恢复，CHAPS 结算在 12:20 恢复，超过两小时恢复目标。已提交 RTGS 的支付和结算指令当天完成，两项结果分别验收。2024 年 7 月 18 日 CHAPS 结算服务中断 245 分钟则源于 Swift Y-Copy 服务中断。《金融市场基础设施原则》（PFMI）第 17 项要求关键 IT 系统按两小时恢复目标设计，并能在中断当天完成结算。 [英格兰银行 2022/23 年报](https://www.bankofengland.co.uk/report/2023/rtgs-and-chaps-annual-report-2022-23) · [英格兰银行 2023/24 年报](https://www.bankofengland.co.uk/report/2024/rtgs-and-chaps-annual-report-2023-24) · [CPMI-IOSCO PFMI 原则 17](https://www.bis.org/committees/cpmi/pfmi/overview) | 串联报文标识、网关、结算队列、状态库和备份恢复点，核对入队、最终状态与参与方回执。平台同时显示队列最老指令等待时长、未结算金额和关键截止时间。确定性检查覆盖主备可读性、恢复点业务一致性及补录幂等性，AI 给出积压趋势和根因候选。使用核验通过的恢复点或已批准备用流程，恢复后对照参与方回执核验最终结算，并核对积压、重复或缺失指令。 |
| **股票开盘和复市前，交易所与参与方必须确认委托和成交状态。** 撮合服务可用时，共享证券参考数据、市场数据或成交回报缺口仍可能影响价格形成，NAS 在线及链路恢复指标无法解释券商各自看到的状态。 | 2020 年 10 月 1 日，东京证券交易所 arrowhead 共享 NAS 的设备 1 内存模块故障，自动切换未工作，交易控制界面和部分行情受影响。手工切换后功能恢复，但此前已撮合的订单有成交回报未送达，部分参与方无法充分准备重报等动作，最终全天停盘。交易所随后制定复市规则和参与方核对流程。 [东证事故报告](https://www.jpx.co.jp/english/corporate/news/news-releases/0060/b5b4pj000003r769-att/trading_system.pdf#page=1) · [东证复市规则工作组报告](https://www.jpx.co.jp/english/corporate/research-study/system-failure/b5b4pj000003rlat-att/english3.pdf#page=3) | 按市场和交易分区关联订单序号、成交回报和行情序列，映射共享 NAS、备用路径及配置版本。以应用端文件读和备用路径实测确认切换条件。交易运营按预案暂停受理并核实未送达回报，验证订单、成交与行情序列，组织参与方确认后开放。验收看回报缺口、参与方状态差异、恢复可交易的实际耗时。 |

采购或自建时，优先验证能否在同一次演练中拿到交易、数据库和存储三层证据，以及复测结论能否写回渠道或运营记录。交易状态、对账和复市条件由业务规则验收。AI 的增量可以用历史复盘回放测量，看能否减少查找共同依赖和确认影响范围的时间。公开资料支持上述故障机制和已披露处置，所列遥测组合、AI 排序和验收指标属于参考设计。

<a id="telecom"></a>

### 运营商

**运营商最难的是把分散在不同网元和数据系统中的状态重新对齐。** 网络恢复后，重试可能仍挤压用户库。计费数据漏传、重复和路由记录失效，则会表现为错账或呼叫送达失败。三个场景依赖不同的数据对象和故障域。平台应同时接入网元信令、数据层事件和业务结果，才能判明存储是触发点、故障放大环节，还是备用路径的一部分。

![运营商三条业务链与存储 AIOps 的处置和业务复测](figures/integrated-telecom.svg)

| 关键业务流与痛点 | 公开现网和事故证据 | 参考处置与验收 |
|---|---|---|
| **移动用户重注册时，传输网已经恢复也可能仍然无法通话或上网。** 失败请求反复鉴权，可能继续排队挤占订阅和位置数据的读写。链路可用率和数据库平均延迟会掩盖特定区域、网元或数据分片的拒绝和状态不一致。 | 2022 年 7 月 2 日 KDDI 的起因是维护中的路由配置错误，位置注册重传随后使 VoLTE 节点和用户数据库拥塞。初次限流未消除拥塞，运营商隔离了部分 VoLTE 节点。中華電信 2025 年报告披露了另一条因果链，用户位置功能（SLF）上线损坏数据库并引发移动语音中断，随后部署了故障时绕过 SLF、直查归属用户服务器（HSS）的机制。NTT DOCOMO 的 5G 技术正文说明统一数据存储库（UDR）从备份恢复后还有通知和状态重同步步骤。 [KDDI 事故与处置](https://www.kddi.com/english/important-news/20220729-01#a02) · [中華電信 2025 永续报告，第 54–55 页](https://www.cht.com.tw/home/cht/-/media/web/pdf/investors/annual-report/2025/2025_sustainabilityl-report_en_v2.pdf?sc_lang=zh-tw#page=54) · [NTT DOCOMO，UDR 数据恢复](https://www.docomo.ne.jp/english/corporate/technology/rd/technical_journal/bn/vol24_3/003.html) | 应用上报注册失败码、重试量和会话建立失败，数据侧上报订阅库分片尾延迟、超时和适用的副本差异。平台按区域、网元、分片及变更时点关联，在满足路由和数据一致性条件后建议限流、隔离异常网元或按预案重同步，再分批放量。用受控终端分区域验证新注册、重新注册、呼入和数据会话，观察重试率是否回落。 |
| **客户开通、停机或使用业务后，首账单和末账单都要可追溯。** 客户关系管理系统的业务状态事件或网络话单漏传、迟到，或补传后被重复消费，可以让批次报绿而账单仍误扣。容量和吞吐只反映传输或存储负载，无法验证某条业务状态、资费版本或话单是否正确入账。 | 澳大利亚 ACMA 调查记录了 Telstra 对固定宽带误收费用的解释，涉及遗留客户关系管理系统与计费系统之间的数据传输错误。该案具体复盘的是套餐数据传递。3GPP TS 32.240 则给出了离线话单从网络侧生成、交计费域生成账单的参考路径。 [ACMA Telstra 调查，第 16–18 段](https://www.acma.gov.au/sites/default/files/2022-04/Investigation%20report%20-%20Telstra%20Corporation%20Limited%20-%20April%202022.PDF#page=4) · [ETSI 发布的 3GPP TS 32.240，第 5.1 节](https://www.etsi.org/deliver/etsi_ts/132200_132299/132240/18.08.00_60/ts_132240v180800p.pdf#page=46) | 分别跟踪客户业务状态事件与话单，关联来源、批次号、业务事件号和资费版本，沿投递队列、话单落盘与入账累计核对。用确定性规则识别缺号、重复、错版本和金额差异，结合积压龄、拒收率及写入错误定位环节。冻结异常批次，从确认完整的原始副本幂等重放，经账务授权发起更正，最后用开通、使用和停机样例核对首末账单。 |
| **紧急呼叫只有送到正确接警中心并可接听才算成功。** 呼叫路由依赖位置与辖区映射、路由配置及可达的备用路径。入口话务量和节点连通可能正常，故障仍会发生在分配、转接或备用路径。 | 美国 FCC 复盘显示，2014 年 4 月 9 日夜间，Intrado 路由分配计数达到上限，无法建立新的中继分配数据库记录，低等级告警和迟缓切换放大了中断。美国 NG911 技术报告给出的参考架构用地理信息系统（GIS）查询路由目的地。英国 Ofcom 对 BT 2023 年 6 月 25 日中断的复盘则指出，错误配置指向无效服务器，首次灾备切换又执行失败。 [FCC 多州 911 事故调查，第 2.2 节](https://docs.fcc.gov/public/attachments/DOC-330012A1.pdf#page=9) · [美国 NG911 技术报告，路由与 GIS 数据](https://www.911.gov/assets/Next_Generation_911_Cost_Estimate_Report_to_Congress_2018.pdf#page=27) · [Ofcom 对 BT 的调查决定，第 4.24–4.31 段](https://www.ofcom.org.uk/siteassets/resources/documents/about-ofcom/bulletins/enforcement-bulletin/all-cases/cw_01274/non-confidential-decision-investigation-into-bt-following-999-emergency-call-service-outage-on-25-june-2023.pdf?v=380903) | 用脱敏呼叫标识连接运营商入口、服务区、路由数据版本和接警中心送达事件。分别查路径可达性、路由记录写入或查询失败及主备数据版本。按协议确认备用链路、容量和辖区样例后，由值班团队切换至已批准的备用路由。经接警中心协调开展受控复测，确认能接听并带有正确的辖区及位置数据。验收看按服务区统计的送达、接通和位置数据完整率。 |

首批可验证的能力是定位大规模重试的放大环节，以及追踪计费数据到业务账单。紧急呼叫侧先用协调演练验证数据和备用路由。纯网络故障也应走独立分支，Rogers 2022 年 7 月 8 日的故障由 IP 路由信息泛洪压垮核心路由器，处置入口在网络配置和核心网。对照历史事件和演练记录，可以用定位准确率、定位时间与业务复测耗时衡量 AI 是否带来增量。公开案例支持数据依赖、故障传播和已披露措施，参考设计中的分片键、遥测、评分和动作权限需按运营商实际架构落定。 [CRTC 委托的 Rogers 独立报告](https://crtc.gc.ca/eng/publications/reports/xonarp2023.htm)

<a id="manufacturing"></a>

### 智能制造

生产计划、现场执行和质量验收依赖不同的数据确认。运维需要知道哪个班次拿不到可执行的订单，哪台工位仍在使用旧图纸，哪些批次缺少放行所需的原始记录。阵列容量、吞吐和时延能提示资源异常，要判断是否会停线、返工或延迟发货，还需要把这些指标关联到工厂、工单、版本和批号。

![智能制造的三条业务链、存储 AIOps 合流和业务复测](figures/integrated-manufacturing.svg)

#### 1. 零件订单交付到线边供料

**零件订单在排产截止前未确认，供料人员就无法按班次准备齐套物料，装配线会在耗尽线边库存后失去开工条件。** 丰田公开的准时化生产流程要求零件按需要的时间、顺序和数量到位。丰田在 2023 年 9 月 6 日公布的复盘中确认，8 月 27 日进行数据库日常维护时因磁盘空间不足出错，次日生产订购系统故障，多台处理零件订单的服务器无法使用。同一系统上的备用功能也发生类似故障，无法切换，导致日本国内工厂停产。8 月 29 日数据迁到容量更大的服务器后系统恢复，工厂于次日复工。公告确认了维护时的空间不足，以及同一系统上的备用功能失效。阵列拓扑和维护的空间需求值未公开。 [丰田准时化生产流程](https://global.toyota/en/company/plant-tours/production-system/) · [丰田生产指示系统事故复盘](https://global.toyota/en/newsroom/corporate/39732568.html)

一个阵列的剩余空间无法说明数据库实例所在文件系统能否完成维护，也无法判断备用实例是否共享同一空间约束。接入时把工厂、订单和班次映射到订单服务、数据库实例、卷和主备故障域。应用上报提交失败、接收确认和最老未确认订单年龄，设施侧上报相关文件系统可用空间、写入错误、备端余量和复制落后量。维护预检用已验证的空间需求、主备故障域和可用恢复点执行规则判断。AI 可利用订单积压、班次截止和变更记录给工厂排处理顺序，并标注供料风险的依据。若库端写入正常、供应商未确认或库存短缺，工单转生产计划或供应链核查。

#### 2. 工程数据下发到航空零件首件验收

**加工工位或检验站拿到的是过时或不完整的工程数据时，机床可以照常加工，首件却可能因制造依据与验收依据不一致而返工，压缩首批交付时间。** 波音供应商标准 D6-51991 Rev O 第 2 节要求控制数字产品定义，安全保存权威数据、供应商衍生数据及用于产品验收的数字检验资料，维护安全备份和灾难恢复流程，并控制生产和检验使用的授权版本及其追溯关系。波音首件检验要求对设计特征提供客观证据，并评估工程、工艺或工装变化是否需要重做全部或部分首件检验。NIST 的研究也验证了连接设计数据、制造数据和检验数据的可行性，并记录了流程间交换缺口。波音公开资料给出了供应商要求，供方现网的文件服务和处置自动化程度需现场确认。 [波音 D6-51991 Rev O 第 2 节](https://www.boeingsuppliers.com/content/dam/boeing/boeingsuppliers/boeing-suppliers/becoming/quality/D6-51991_REV_O.pdf#page=7) · [波音首件检验要求](https://www.boeingsuppliers.com/become/quality/fai) · [NIST 数字线程验证](https://www.nist.gov/publications/testing-digital-thread-support-model-based-manufacturing-and-inspection)

读时延正常、文件可打开，仍可能读到旧副本。平台以件号、工单、授权修订和发布清单为线索，关联计算机辅助设计与制造文件、检验程序、站点签收及存储对象版本。应用信号记录发布与签收时间、缺件和版本差异，设施信号记录对象读错、站点路径可达性和复制进度。规则按当前获准修订校验清单、文件完整性及衍生关系。AI 可把同次发布影响的工单和工位汇总给质量与生产团队。正式批准尚未完成时，由工程变更流程处理，恢复任一可读版本会增加配置风险。

#### 3. 原始检验数据归档到制药批次放行

**批次已生产完，但原始检验数据、审计追踪或偏差记录无法核验时，质量部门缺少放行依据，待审批次会占用库存并延迟发运。** 美国 21 CFR §§211.188、211.192、211.194 要求成品药按批记录生产和控制信息，保存完整的必要实验室数据，并由质量部门在放行前审查批准生产与控制记录。FDA 在 2024 年 11 月 21 日给 LCC 的警告信中记录，该公司称面向美国市场药品的部分电子原始分析数据已丢失。检查还发现原始记录有超标结果，最终报告却显示合格，且未见超标调查。公开材料支持批次证据缺失和不一致的风险，未确认电子数据丢失机制。 [美国成品药法规原文](https://www.govinfo.gov/content/pkg/CFR-2025-title21-vol4/pdf/CFR-2025-title21-vol4.pdf#page=189) · [FDA 对 LCC 的警告信](https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/lcc-ltd-688576-11212024)

备份成功率只反映作业状态，批次记录及其原始证据能否同时恢复要单独核验。用批号、样品号、试验执行编号将电子批记录、实验室信息系统、仪器原始文件、审计追踪和恢复点连接起来。应用记录预期证据与已归档证据、超标调查和签批状态，设施侧记录原始对象读取失败、归档写入和可验证恢复点。规则校对批记录、原始文件和审计轨迹的完整性及批次归属，AI 可按临近放行时点和共用数据源整理待查批次。若原始数据从未留存或偏差未经调查，由质量管理流程核查，工单持续保留待审状态。

| 业务流 | 公开观察 | 参考处置和业务复测 | 验收指标 |
| --- | --- | --- | --- |
| 零件订单到供料 | 丰田曾迁移数据至容量更大的服务器，次日复工。 | 预检不足时暂停维护，由责任人安排扩容或受控切换。恢复后按唯一订单编号核对遗漏和重复，抽测受影响工厂从订单提交、接收到车间确认可执行。 | 截止前有效订单确认率、最老未确认订单年龄、受影响班次、故障至首班供料确认耗时。 |
| 工程数据到首件验收 | 波音要求可追溯到授权权威数据，NIST 研究记录数据交换缺口。 | 暂停分发差异数据并标记受影响工单，经工程和质量批准从受控副本恢复指定修订并重发。加工、检验两端验明同一获准修订及其衍生关系，由质量人员确认首件证据可用。 | 首件清单中授权版本一致率、站点发布至签收时延、受影响工单和工位数。 |
| 原始检验数据到批次放行 | FDA 检查确认 LCC 的批次质量数据存在可追溯性缺口。 | 质量部门将批次置于待审。按批准的程序在隔离环境恢复已留存的原始证据与审计轨迹，逐批复核样品与结果，最终由质量部门作出决定并留痕。 | 按批次应有证据可核验率、未齐备批次数、积压批次年龄、故障至质量审查恢复耗时。 |

<a id="healthcare"></a>

### 医疗

检查、给药和备血都有临床时间窗。数据库或影像归档恢复连接后，院方还需要确认检查资料能被临床端读取、停机期间的医嘱可以逐笔核对、输血科能把发血结果回传到手术团队。存储 AIOps 需要把可用性、完整性和数据时效映射到这些临床结果，由各业务负责人按科室和优先级确定目标。

![医疗三条临床业务链、存储 AIOps 合流和业务复测](figures/integrated-healthcare.svg)

#### 1. 影像采集到临床阅片及报告可见

**设备采集完成后，影像索引、图像实例或阅片路径任一环节不可用，医生就可能无法按时阅片，已排定的筛查和其他服务需要调整。** 英国 Gateshead Health 在 2025 年 4 月通报影像归档与通信系统（PACS）故障，暂停部分乳腺筛查预约。4 月 17 日确认 PACS 恢复全院使用并解除重大事件响应，后续仍需改约和重启暂停的服务。公开公告未归因至具体存储设备。IHE 的影像工作流描述了开单、采集、保管和查看的系统交接，DICOM 规范要求实现方说明其图像保管承诺的期限、检索能力等。新西兰健康与残障专员的另一项调查确认，一份 MRI 报告已在系统中，却因行政签发环节延迟而未及时对临床可见。 [Gateshead 故障通告](https://www.gatesheadhealth.nhs.uk/news/service-update-temporary-disruption-to-diagnostic-services/) · [Gateshead 恢复通告](https://www.gatesheadhealth.nhs.uk/news/gateshead-health-stands-down-the-critical-incident-following-the-it-system-disruption/) · [IHE Scheduled Workflow.b](https://wiki.ihe.net/index.php/Scheduled_Workflow.b) · [DICOM PS3.4 J.1 图像保管承诺](https://dicom.nema.org/MEDICAL/Dicom/2025e/output/html/part04.html#sect_J.1) · [新西兰健康与残障专员 MRI 结果调查](https://www.hdc.org.nz/decisions/search-decisions/2023/20hdc00167/)

存储读写时延反映单段路径。应用应按院区、检查编号和影像检查标识关联开单、影像接收确认、归档保管确认、临床调阅及报告送达，平台再关联 PACS 索引库、归档对象、站点网络和恢复点。规则分别验证索引可查、应有图像实例完整且可拉取、报告在临床端可见。AI 可按站点、检查设备和变更时间归纳超时集中在哪一段。若影像可读但报告停在人工授权环节，由放射科核查发布流程。

#### 2. 急诊及住院用药医嘱到给药记录

**药房和护理人员看不到当前获准的医嘱，或纸质停机记录迟迟未核对，临床会遇到漏给、延迟和重复执行的风险。** Ascension 在 2024 年 5 月 8 日报告网络安全事件影响部分系统访问，启动临床停机操作流程，6 月中旬恢复电子病历（EHR）访问。合作方 R1 在向美国证交会提交的季度报告中确认，部分用药、检查与操作的下单流程受到影响，期间采用人工和纸质流程，6 月 14 日 EHR 恢复公布后供应商开始重连。公开资料没有按院区披露药嘱接口和备份恢复点。美国卫生系统药师协会的指南将电子病历、药房系统和护理环节作为影响用药安全的共同依赖。 [Ascension 2024 财年管理层报告](https://about.ascension.org/-/media/project/ascension/about/section-about/financials/2024/ascension-management-discussion-and-analysis-q4-fy24.pdf#page=3) · [R1 季报](https://www.sec.gov/Archives/edgar/data/1910851/000162828024045105/ah-20240930.htm) · [ASHP 医院用药安全指南](https://academic.oup.com/ajhp/article/75/19/1493/5139896)

EHR 能登录、数据库能写入，药房仍可能收不到撤销或替代旧医嘱的指令。以就诊与医嘱令牌、医嘱修订和消息序号对照应用写入、药房确认、电子给药记录以及接口队列。设施侧关联事务恢复点、数据库提交异常、队列深度与连接状态。规则检查消息顺序、当前版本、签收和重复，AI 按病区和院方已有的业务优先级整理待核对记录。接口路由错误或药房待审核也会造成同类积压，需按应用回执归属转交相应团队。

#### 3. 手术用血申请到配血及发血回执

**血库无法取得可追溯的血型、抗体筛查与交叉配血结果时，手术团队无法按原计划获得适配的血制品，急诊互助、应急用血与择期改期会同时挤压可用能力。** 2024 年 6 月 3 日 Synnovis 事件中，NHS Blood and Transplant 确认上述配血相关实验室系统访问受阻。接援团队延长工作时间并优先处理紧急病例，受影响医院对 O 型 Rh 阴性血的需求上升。NHS England 于 10 月 4 日通报，输血实验室 IT 系统重连已使合作信托恢复发放各血型血制品。Guy’s and St Thomas’ 的年报同时确认，该信托的电子交叉配血在 10 月全面恢复。NHS England 通报的 1,710 例延期择期操作是两个受影响最严重信托的事件总体影响，配血单项所致延期未单列。 [NHSBT 2024–25 年报第 97 页](https://assets.publishing.service.gov.uk/media/6878a0f80263c35f52e4dcd3/nhsbt-annual-report-and-accounts-2024-to-2025.pdf#page=97) · [NHS England 10 月 4 日恢复进度](https://www.england.nhs.uk/london/2024/10/04/almost-all-services-back-on-track-after-cyber-attack-hit-south-east-london/) · [Guy’s and St Thomas’ 2024–25 年报](https://www.guysandstthomas.nhs.uk/media/14332/Annual%2Breport%2B202425#page=9)

实验室数据库、院际接口、血袋实际库存和发血权限分别约束该流程。用机构、用血申请与样本令牌关联实验室登记、配血结果、血库发血记录和临床签收，再映射实验室数据存储、可用恢复点和互联链路。应用侧记录待配血、待发血时长及互助实验室回执，设施侧记录数据库写入、复制与院际接口连接。规则校验同一申请对应的样本、结果、血袋与发血状态。AI 可识别某站点的积压增长并向值班团队汇总受影响的服务。同样的未发血也可能来自库存短缺或样本待采集，值班输血团队保留临床优先级和发血决策。

| 业务流 | 公开观察 | 参考处置和业务复测 | 验收指标 |
| --- | --- | --- | --- |
| 影像归档到阅片 | Gateshead 以替代方式支持部分调阅，PACS 恢复后进行改约、重启服务。 | 启用经批准的备用阅片路径，隔离恢复并核验索引与影像对象。由放射科在临床工作站复测新检查入库、历史检查调阅及报告送达，核清取消和延迟的检查。 | 临床端调阅成功率及 P95 首图时间、有影像无报告的超时数、待改约检查数。 |
| 医嘱到给药 | Ascension 和 R1 确认使用停机流程，供应商在 EHR 恢复公布后开始重连。 | 按医院停机预案工作，恢复后由药师和护理人员核实有效与撤销医嘱、药房回执及纸质给药记录，批准后补录，复测确认无重复执行。 | 医嘱至药房确认时延、待对账医嘱和给药记录数、重放冲突数、业务队列清理耗时。 |
| 用血申请到发血 | NHSBT 扩班承接紧急配血，实验室 IT 重连后合作信托恢复发放各血型血制品。 | 由输血科启动经核准的互助和停机方案。恢复后用测试申请验证样本登记、配血结果与测试发血回执能在临床端对上，由输血科对账停机期间的实务记录。 | 分优先级配血与发血周转时间、结果与回执匹配率、逾期申请数、互助路径积压。 |

医疗平台宜用受控的业务关联令牌、事件时间、状态和访问审计作为运维输入，患者身份、影像和用药内容保留在获授权的临床系统。平台输出应指到负责科室、受影响的业务时窗和已核验的证据。跨站点恢复、医嘱对账与发血均由业务责任人确认。复测须记录应用端的完成时间及未解决积压，供停机响应结束时审核。

<a id="market"></a>

## 市场趋势、厂商与托管运维

公开资料核验至 2026 年 12 月 11 日。范围覆盖企业级存储、服务器及虚拟化、数据中心与园区网络、跨域运维平台和托管服务。市场份额用于选择对标对象，案例用于判读生产使用范围，产品技术文档用于确认接口、可执行动作和验证步骤。

### 市场进展

1. **多品牌的资产发现、事件归并和辅助排障已经有生产应用。** 原厂原生遥测仍提供更细的硬件、端口、卷等对象信息，跨域平台更擅长把业务、设备、近期变更和告警放进同一事故上下文。交通银行的 DataMaster 项目已披露跨计算、存储和基础设施的 Agent 协作与分析报告。瑞士空港服务商 Swissport 已把 CloudWatch 告警、Halo ITSM 和 AWS Ops Agent 串起来，消除重复及噪声后称工单减少 35%–45%，公开结果止于调查发现进入工单。 [交通银行 DataMaster 案例](https://e.huawei.com/cn/case-studies/solutions/storage/bank-of-communications) · [AWS 客户案例](https://aws.amazon.com/ops-agent/customers/)
2. **可部署的自动化集中在有界动作。** 常见路径包括原厂 Call Home 自动派单、确定性脚本与批量升级、受控扩容、特定内存错误的设备自愈。NetApp 公开示例细化到读取事件、修改 ONTAP 卷、检查异步任务、回读卷配置。Kyndryl 与三菱汽车披露了实际自动恢复的事件比例，且案例记载客户与托管商按月设目标、按日核查趋势。规模化依赖场景和流程迭代。 [NetApp 卷扩容工作流](https://docs.netapp.com/us-en/active-iq-unified-manager-918/api-automation/concept_ontap_troubleshooting_workflow.html) · [三菱汽车案例](https://www.kyndryl.com/content/dam/kyndrylprogram/doc/en/2024/mitsubishi-motors.pdf#page=3)
3. **智能体正进入变更前评审、处置编排和证据整理。** AWS Ops Agent 的文档展示了对接外部工单、事件关联、自动调查和审核后执行缓解计划，部分领域功能标有预览状态。Kyndryl 披露其预防能力已交付客户，结合应用性能、资源争用和配置变动做根因分析，并保留专家验证。Uptime Institute 也观察到数据中心运营从试验进入范围受限的早期生产，运营风险、治理和数据质量仍约束推广。 [AWS 事故响应文档](https://docs.aws.amazon.com/devopsagent/latest/userguide/production-operations-autonomous-incident-response.html) · [AWS Ops Agent 发布说明](https://aws.amazon.com/blogs/mt/aws-ops-agent-evolution-of-aws-devops-agent/) · [Kyndryl 2026 年产品发布](https://www.kyndryl.com/us/en/about-us/news/2026/05/kyndryl-bridge-agentic-ai-proactive-it-operations) · [Uptime Institute 公开摘要](https://intelligence.uptimeinstitute.com/resource/ai-automation-moves-pilots-early-production)

### 存储厂商对标

#### 对标样本的市场口径

| 范围和口径 | 公开结果 | 用途和边界 |
| --- | --- | --- |
| 全球外部 OEM 企业级存储系统，2026 年第二季度，IDC 厂商营收 | Dell 23.8%、华为 11.3%、NetApp 9.6%、Everpure（原 Pure Storage）8.1%、HPE 6.8%。全球厂商营收 103.415 亿美元，同比 +33.6%，IDC 指出价格上涨是主要驱动。 | 使用 IDC 同季度、同口径的五家厂商做全球对标。硬件收入与 AIOps 渗透率、运维付费规模分别衡量。 [IDC 季度发布及原始份额表](https://www.idc.com/resource-center/press-releases/2q2026-ess-tracker/) |
| 中国企业级存储系统，2025 年年度跟踪及 2026 年第二季度区域数据 | 浪潮信息转引 IDC 年度跟踪称，中国 2025 年销售额 74.4 亿美元，同比 +7.4%，浪潮信息销售额份额 10.5%、出货量份额 10.6%，两项均为前二。IDC 全球季度发布称，中国 2026 年第二季度外部 OEM 企业级存储系统厂商营收约 22 亿美元，同比 +20.7%。 | 全年来源为厂商转引，销售额与出货量分别统计。季度区域数据提供市场量级，公开稿未发布当季中国厂商榜。 [浪潮信息转引 IDC 2025 年跟踪](https://www.ieisystem.com/about/news/22351.html) · [IDC 季度发布及区域数据](https://www.idc.com/resource-center/press-releases/2q2026-ess-tracker/) |
| 中国软件定义存储，IDC 季度跟踪的厂商披露 | 新华三披露 2025 年全年份额 11.1%、排名第二。其 2026 年第一季度新闻将 16.1%、第一表述为中国分布式存储，来源为 IDC 当季 SDS 跟踪。 | 为相关细分市场的单厂商披露，保留来源原有时期和名称。 [新华三 2025 年全年披露](https://www.h3c.com/cn/d_202605/2847598_30008_0.htm) · [新华三 2026 年第一季度披露](https://www.h3c.com/cn/d_202607/2887201_30008_0.htm) |
| 中国 AI 就绪数据存储基础设施，IDC MarketScape，2026 年 9 月，CHC54132926 | 以厂商能力和战略评估 15 家厂商，领导者包括华为、浪潮数据、VAST Data、新华三和中科曙光，组内无名次。IDC 将产品与服务范围和中国落地项目作为入选条件。 | 选取中国市场有公开落地的技术对标样本。厂商评估范围为 AI 就绪存储基础设施，AIOps 自愈成熟度仍需单独核验。 [IDC MarketScape 公开摘要](https://www.idc.com/resource-center/blog/idc-marketscape%E6%9C%80%E6%96%B0%E8%AF%84%E4%BC%B0%EF%BC%9Aai-%E6%8A%95%E8%B5%84%E8%BF%9B%E5%85%A5%E8%B6%85%E7%BA%A7%E5%91%A8%E6%9C%9F%EF%BC%8Cai-rdsi%E6%98%AF%E5%A2%9E%E9%95%BF%E5%9F%BA%E7%A1%80/) |

#### 产品在实际工作流中的作用

| 厂商与工具 | 对象颗粒度和覆盖 | 输出与可以接续的动作 | 选型验证重点 |
| --- | --- | --- | --- |
| 华为 iMaster DME／iMasterCloud DME IQ | 本地 DME 以软件或一体机部署，南向纳管华为存储、第三方存储、交换机和主机。DME IQ 产品页以华为存储云端运维为主，具名案例也部署于部分服务器和网络设备。 | 本地 DME 输出集中告警、健康巡检、趋势预测和 Agent 分析建议，文档给出业务变更模拟、自动资源发放、通过 API/脚本/插件对接 ITSM。DME IQ 提供健康与风险、远程诊断、升级、Call Home 和工单进度。 | 按型号、固件、对象和操作分开核查第三方纳管深度，现场用卷/LUN、文件系统、主机映射、复制关系和路径逐项验证读取、指标、变更与回读。原厂 Call Home 需绑定华为维保，客户 ITSM 工单对接需实测。 [iMaster DME](https://e.huawei.com/cn/products/storage/data-management/data-management-engine) · [DME IQ](https://e.huawei.com/cn/products/storage/data-management/eservice) |
| Dell APEX AIOps Infrastructure Observability（原 CloudIQ） | 支持的 Dell 存储、服务器、超融合和 PowerSwitch。结合 PowerStore Manager 可深入观察阵列、卷和端口等对象。 | 输出健康评分、性能异常、工作负载争用和容量预测，可通过 Dell API 对接自动化。云端观测和设备执行各自有权限与版本要求。 | 核查混合品牌的第三方遥测采集、所购设备与支持合同，以及拟执行动作的 API、变更回执和复测。供应商旧调查的 2–10 倍问题处理提速是调查区间。 [Dell 观测技术说明](https://www.dell.com/en-us/infohub/articles/cloudiq-cloud-based-monitoring-for-your-dell-technologies-it-environment) · [PowerStore Manager 技术说明](https://www.dell.com/en-us/infohub/articles/dell-powerstore-manager-overview-1) |
| NetApp Digital Advisor／Active IQ Unified Manager／ONTAP | Advisor 接 NetApp AutoSupport 系统遥测，Unified Manager 针对 ONTAP 深入至集群、节点、卷和本地层。 | 预测、风险与建议、自动支持报案、部分风险可通过 `Fix It` 处理。公开网关文档给出卷扩容的写入、任务状态和设备回读。Advisor API 正逐步迁移至 GraphQL，MCP 文档仍要求早期访问审批。 | 区分 Advisor 外部遥测与 Unified Manager/ONTAP 执行权限。扩容后同时验证主机可见容量和业务 I/O，覆盖设备回读之外的效果。 [AutoSupport](https://docs.netapp.com/us-en/active-iq/concept_autosupport.html) · [Advisor API](https://docs.netapp.com/us-en/digital-advisor-automation/learn-about.html) · [卷扩容样例](https://docs.netapp.com/us-en/active-iq-unified-manager-918/api-automation/concept_ontap_troubleshooting_workflow.html) · [MCP 接入条件](https://docs.netapp.com/us-en/digital-advisor-automation/get-started-digital-advisor-mcp.html) |
| Everpure Pure1 | 托管的 Everpure 阵列及其存储对象，可关联 VM 行为和存储性能。 | 健康、风险、性能、容量趋势、通知与报告。文档列出 AI Copilot、Workflows、REST API 及快照和复制管理。 | 用已购型号演示拟开通的 Workflow、角色、实际调用与回执。VM 到存储的关联需确认虚拟化环境接入，跨品牌故障需外部拓扑补齐。 [Pure1 文档](https://support.everpuredata.com/p/pure1) |
| HPE InfoSight／GreenLake Data Services | InfoSight 支持指定 HPE 产品线。HPE GreenLake 按块、文件和对象提供服务，API 文档明确现有储存产品覆盖 Primera、Nimble Gen5、Alletra 6K/9K/MP 等。 | InfoSight 提供系统遥测与远程支持，GreenLake 提供资源配置、监控和管理 API，可查询异步任务并支持双人授权相关资源。 | 从型号、服务组合及 GreenLake 区域核验监控输出、权限和 API。双人授权、任务状态和业务复测分开验收。 [HPE 存储遥测与 Call Home](https://support.hpe.com/hpesc/public/docDisplay?docId=a00118628en_us&page=GUID-87DCBC5D-4051-4D77-BCA3-9A00794BB43A.html) · [GreenLake API](https://developer.hpe.com/greenlake/data-services-on-the-hpe-greenlake-platform/home/) |
| 浪潮数据 InView | 浪潮存储多设备平台，覆盖系统、硬盘、资源、拓扑等。 | 状态监测、容量预测、硬盘预警、巡检、诊断、批量配置、定时快照及容灾。官方用户手册能核实操作界面和支持范围。 | 针对设备代次和部署方式验证已授权写操作、资产映射和自动工单，现场演示异常转人工及业务复测。 [InView 产品页](https://www.inspur.com/lcjtww/2526546/2526538/glfw/2025100915293385216/index.html) · [InView 7.2.1 用户手册](https://www.inspur.com/eportal/fileDir/active_download/userBook/AS5500G5%2825%29/%E6%B5%AA%E6%BD%AE%20InView%20%E7%BB%9F%E4%B8%80%E6%99%BA%E8%83%BD%E5%AD%98%E5%82%A8%E7%AE%A1%E7%90%86%E5%B9%B3%E5%8F%B0%E7%94%A8%E6%88%B7%E6%89%8B%E5%86%8C%20V7.2.1.pdf#page=8) |
| 新华三 UniStor／U-Center 5.0 | 使用 U-Center 监控 UniStor Polaris UltraStor 的公开配置例覆盖设备和存储池等对象。另选 X10000 时需按分布式产品线确认集群/节点的监控覆盖。 | 监控概览、性能和状态，文档适合验证集成和指标颗粒度。对接工单及自动处置需具体实施证据。 | 要求使用实际型号演示告警关联、外部工单状态、变更和回读，区分传统阵列与分布式产品。 [U-Center 配置示例](https://www.h3c.com/cn/Service/Document_Software/Document_Center/SDN/Catalog/U-Center/U-Center_5.0/Configure/Typical_Configuration_Example/H3C_U_Center_5.0_CE-22765/19/) · [UniStor X10000](https://www.h3c.com/cn/Products_And_Solution/Storage/H3C/Products/Mass_Storage_Device/Products_Series/Software/H3C_UniStor_X10000/) |
| VAST Data Uplink／VMS | VAST 集群、计算节点、存储节点、SSD、保护策略等 VMS 对象。 | Uplink SaaS 展示性能、容量预测、告警和事件，用户可创建支持请求。VMS 用 REST 管理。 | 审查 Call Home 与门户的启用设置，以及上送字段。公开文档披露日志、文件夹名、用户和 IP 等字段可能被收集，可配置混淆但会影响支持诊断。 [VAST Uplink](https://docs.vastdata.com/develop/docs/about-vast-uplink) · [VMS REST API](https://kb.vastdata.com/docs/vast-rest-api-overview) |
| 中科曙光 ParaStor／FabricView | ParaStor 面向并行文件和训练/推理数据，FabricView 产品发布面向集群网络设备、端口及光模块。 | ParaStor 公开资料更聚焦统一存储与数据访问，FabricView 公布了配置自动化、性能监测和故障诊断。 | 场景验证应拿到当期商用版本的存储遥测与控制接口、网络动作范围及业务复测证据。曙光保修政策对第三方交换设备或应用环境导致的问题设有范围限制。 [曙光全栈方案发布](https://www.sugon.com/cut?id=3033&nav_id=48) · [曙光售后政策](https://www.sugon.com/after_sale/policy?sh=1) |

### 华为计算和数通

| 领域 | 能处理的步骤与输出 | 公开数字的口径和验收重点 |
| --- | --- | --- |
| **服务器计算** FusionDirector 与 iBMC | FusionDirector 做资产盘点、告警、自动创建问题单和批量升级，主流非华为型号列在基础管理范围。iBMC 从带内/带外部件和传感器做诊断，针对内存故障使用本地模型推理并进行隔离/修复，也提供固件与远程管理。 | FusionDirector 官网宣称最高诊断准确率 93%、内存自愈覆盖 85.44% 宕机场景、降低宕机率 50%、硬盘提前 7–30 天预警。原文未公开对应设备、样本、时间窗或对照组。现场按型号、硬件故障类型和固件验证，产出问题单、操作回执以及 OS/业务读写或负载复测证据。 [FusionDirector](https://e.huawei.com/cn/products/computing/kunpeng/accessories/fusiondirector) · [iBMC](https://e.huawei.com/cn/products/computing/kunpeng/accessories/ibmc) |
| **数据中心网络** NCE-FabricInsight 与 NCE-Fabric | FabricInsight 基于遥测、网络流与拓扑输出拥塞、异常路径和故障范围。NCE-Fabric 做控制、编排、服务配置及特定场景一键修复。控制面动作须核对适用设备、网络域、授权和回滚范围。 | 民生银行实际部署披露从 SNMP 5–15 分钟轮询到实时订阅、毫秒级网络流量检测，属于采集粒度改善。Tolly CloudFabric 测评覆盖 6 类 39 个细分、150 余项测试，评分 4.02/L4 属测试指标体系。生产验收应按实际业务流探测、变更记录和回退场景重做。 [民生银行](https://e.huawei.com/cn/case-studies/industries/finance/2022/cloudfabric-cmbc) · [FabricInsight](https://e.huawei.com/en/products/network-analysis/fabricinsight) · [NCE-Fabric](https://e.huawei.com/sg/products/network-analysis/imaster-nce-fabric) · [Tolly 测评](https://reports.tolly.com/publications/224102) |
| **园区网络** CampusInsight、NCE-Campus 与 NetMaster | 客户端接入体验、协议跟踪、网络数字地图和应用体验可辅助定界。NetMaster 对定义范围的无线故障生成诊断和优化策略，产品材料描述自动纠正。 | 华为 2026 年发布称覆盖 8 类 34 种故障研判链路、80% 无线故障自动解决、平均修复由天级缩至分钟级，未公开样本和分母。无线覆盖应按场景、设备型号及业务探测验证，与数据中心 LAN/SAN 分开核算。 [华为园区数通发布](https://e.huawei.com/en/news/2026/solutions/enterprise-network/ranks-no1-gartner-critical-capabilities) |

### 具名案例与托管实践

| 客户、平台与场景 | 从输入到处置的公开链路 | 数字与证据边界 |
| --- | --- | --- |
| **Informàtica Feu（IFEU）× 华为 DME IQ**，西班牙存储托管 | 华为设备云端纳管及告警 → 某教育企业存储发生异常 → 平台几分钟内完成根因分析并派发工单 → 工程师远程调参 → 业务恢复。 | 90% 指 IFEU 的华为设备纳管覆盖，15 分钟内恢复是单次事故，厂商披露的 Co-Care 续签率 95% 属合同运营结果。托管商具名，下游教育企业匿名，具体参数、审批、复测信号和工单关闭记录未公开。 [IFEU 案例](https://e.huawei.com/cn/case-studies/solutions/storage/informatica-feu-sl) |
| **亮通网络 × 华为 DME IQ**，国内存储服务商 | 制造客户接入 FusionCube、DCS 虚拟化、OceanProtect 等 → 平台分析与自动建单 → 通知工程师并快速处理。对外提供巡检和设备维保经营能力。 | 披露观察期内的 3 次问题都自动建单，观察期长度、各次变更、复测和故障恢复时间未公开。另有 40 分钟是实验室扫码开局交付，包含规划、加载配置和调试。 [亮通网络案例](https://e.huawei.com/cn/case-studies/solutions/storage/littech) |
| **土耳其 İşbank × 华为 DME IQ**，云端设备运维 | 接入服务器、存储及网络设备 → 告警经 Call Home 分析 → 严重问题自动建单并通知远程专家 → 每两周做一次自动巡检。 | 能核实自动工单和巡检频度。具体变更配置、审批、复测和统计样本未公开。 [İşbank 案例](https://e.huawei.com/cn/case-studies/solutions/storage/is-bankasi-sureclerini-dme-iq-ile-donusturuyor) |
| **交通银行 × 华为 iMaster DME DataMaster**，存储与计算联合实践 | 现场输入运维问题或设备日志、指标 → 知识图谱/RAG 和编排器调计算、存储与基础设施 Agent → API 获取证据 → 分析报告和建议。文中示例为查询虚拟机 CPU 性能。 | 厂商披露单轮问答准确率超 90%、多轮对话理解融合度 85%+，未披露题量、标注标准和故障样本。能核实跨系统调查与输出，正文未披露该场景的工单、执行实际写入、复测和关闭。 [交通银行案例](https://e.huawei.com/cn/case-studies/solutions/storage/bank-of-communications) |
| **三菱汽车 × Kyndryl Bridge**，混合基础设施托管 | 现有软件数据、服务器/存储/网络库存 → 可观测分析、识别可减少或自动化的事件 → 无代理配置工具可做变更、补丁和升级，部分事件自动恢复，ChatOps 可检查状态和运行 playbook。 | 月事件数从 2022 年 10 月 3,200 降至 2024 年 3 月 1,100，厂商报下降 65%。后一个月事件中 37% 自动恢复。使用 ChatOps 的平均故障恢复时间从 120 分钟到 35 分钟，平均计算的事件数与级别未公开。案例有实际自动处置和恢复数据，未公开单次工单/审批、脚本、业务复测及回滚结果。 [三菱汽车案例第 3–4 页](https://www.kyndryl.com/content/dam/kyndrylprogram/doc/en/2024/mitsubishi-motors.pdf#page=3) |
| **Belk × TCS/Digitate ignio**，门店 IT 托管 | 门店、电子商务、供应链交易及系统指标 → 预测和门店仪表盘 → 健康检查、基础设施补丁和证书监控续期等场景自动执行。 | 供应商披露自动化 290 多个用例、58% 的事件由 AI 监控主动覆盖、工单同比减少 10%，并称门店中断减少 90%。各数字分母与指标不同，原始事件表和单次执行复测记录未公开。 [Belk 案例](https://www.tcs.com/what-we-do/industries/retail/video/tcs-ignio-aiops-secure-ai-edge-operations) |
| **IBM CIO × Turbonomic**，OpenShift 资源管理 | 实时应用用量与分配 → 建议并自动调整 CPU/内存等资源 → 团队追踪资源请求与限制降幅。 | 每月约 45,000 次动作，自动调整覆盖 88% 非生产应用及 42% 生产应用，报告 CPU requests 减少 64%。这是 IBM 自用案例和资源效率指标，未披露单动作的工单、延迟及错误率复测。 [IBM CIO 案例](https://www.ibm.com/case-studies/cio-office-turbonomic) |
| **Nubank × AWS FIS / DevOps Agent**，云上灾备演练 | Argo Workflows 编排，AWS FIS 注入 AZ/EKS 故障并按时限和安全指标自动结束故障注入，k6 并行发出合成业务流量。DevOps Agent 收集指标、日志和告警，按流量迁移、替代节点恢复、数据恢复等条件关联证据并生成报告。墨西哥一次演练终止 900 多个 EKS 实例。 | Nubank 与 AWS 的 2026 年 10 月工程报告披露，单轮由约 4.3 小时降至约 40 分钟，单轮成本降 91%，当年 9 次测试的工程投入降 43%，覆盖 160 多条关键业务流，业务影响分析识别总数为 300 多条。证据包括计划内灾备演练的执行、回退和业务探测。 [Nubank 与 AWS 联合工程报告](https://aws.amazon.com/blogs/mt/how-nubank-automated-disaster-recovery-with-the-aws-devops-agent/) |

托管选型按责任范围区分。原厂伙伴以 IFEU、亮通网络为例，可承接建单、工程师处理、巡检和维保，需明确定义客户工单同步、配件与现场时限。Kyndryl Bridge、TCS ignio 一类服务覆盖跨设备、应用和流程的持续运营，采购时核对 7×24 响应、RACI、远程操作授权、跨厂商升级路径、演练以及证据留存。ServiceNow 的事件规则可建单、对告警绑定子流程和选择人工或自动执行，外接的运行手册和复测系统决定实际闭环深度。 [IFEU](https://e.huawei.com/cn/case-studies/solutions/storage/informatica-feu-sl) · [Kyndryl Bridge](https://www.kyndryl.com/us/en/about-us/news/2026/05/kyndryl-bridge-agentic-ai-proactive-it-operations) · [TCS ignio](https://www.tcs.com/what-we-do/industries/retail/video/tcs-ignio-aiops-secure-ai-edge-operations) · [ServiceNow 告警管理规则](https://www.servicenow.com/docs/r/it-operations-management/event-management/create-alert-management-rule.html)

### 选型建议

先用一个可控的存储容量或时延场景，检验原厂对象级遥测和执行接口、跨域平台关联能力、客户 ITSM 工单和独立业务验证是否能串接。要求厂商在实际设备型号及版本上演示从事件、审批到执行回执、设备回读、业务探测和关闭的记录。卷扩容可逆性须单独验证。容量和硬盘预警须同时报告提前量、精确率、召回率和告警数，自动化覆盖率同时报告对全部事故与已批准事件的比例。 [NetApp 扩容及回读示例](https://docs.netapp.com/us-en/active-iq-unified-manager-918/api-automation/concept_ontap_troubleshooting_workflow.html) · [参考落地与验收](README.md#delivery)

<a id="delivery"></a>

## 参考落地方案与验收

以业务上报的失败、积压或超时触发事件。把业务对象、应用实例、访问路径、存储对象和保护关系放到同一条记录里，再由运维平台派单、调用已获批准的工具和收集复测。应用链路可用 OpenTelemetry 关联日志与追踪。存储和网络通常只能提供自身对象 ID，平台要用生效时段明确的依赖映射接上这段链路。 [OpenTelemetry 日志关联规范](https://opentelemetry.io/docs/specs/otel/logs/) · [Microsoft 可靠性工作负载监控设计](https://learn.microsoft.com/en-us/azure/well-architected/reliability/monitoring)

![业务、计算与接入、网络、存储和保护共同接入 AIOps，处置后复测回到业务端](figures/integrated-aiops.svg)

### 数据从哪里来，怎么进入同一条工单

| 层面 | 最少需要的数据 | 工具输出与对接 | 缺失时的处理 |
|---|---|---|---|
| 业务及应用 | 服务、实例、业务对象令牌、开始及结束时刻、完成状态、回执或积压年龄 | 应用埋点、业务探针与任务审计日志。追踪框架可提供 trace/span 关联，业务定义完成状态 | 只有整体服务指标时先给影响范围，受影响业务对象交业务组核对。 [OpenTelemetry](https://opentelemetry.io/docs/specs/otel/logs/) |
| 主机及计算 | 主机 ID、挂载点/设备标识、备选路径、等待、队列和硬件事件 | 主机探针、iostat、iBMC 或 FusionDirector。使用主机和设备标识形成可追溯映射 | 主机等待高而阵列正常时查接入、协议或应用阻塞。 [iostat 手册](https://man7.org/linux/man-pages/man1/iostat.1.html) · [华为 FusionDirector](https://e.huawei.com/cn/products/computing/kunpeng/accessories/fusiondirector) |
| 网络 | 源端和目的端、流路径、链路事件、区域、变更或切换窗口 | 适配 IP 网络的 FabricInsight 及链路探针，FC SAN 用相应交换管理工具。网络对象按路径和有效时间关联 | 路径未知时保留网络责任域并分配补证任务。 [华为 FabricInsight](https://e.huawei.com/cn/products/network-analysis/fabricinsight) |
| 存储及备份 | 卷、共享、池、复制对、可用容量、读写失败、恢复点及存储任务 ID | DME、阵列原生 API 或备份原生工具。现场先验证型号、版本、最小颗粒度和受支持操作 | 只有设备级数据时保留设备级结论。保护作业成功后仍需在恢复目标验证数据。 [华为 DME](https://e.huawei.com/cn/products/storage/data-management/data-management-engine) · [Veeam 会话 API](https://helpcenter.veeam.com/references/vbr/13/rest/1.3-rev3/tag/Sessions/index.html) |
| 事件及作业控制 | 告警、事件单、批准人、变更对象、设备任务和复测关联标识 | ServiceNow ITOM/ITSM 或相应现有平台。预案用 AWX 或原生作业记录输入、分支和结果 | 原始事件与聚合结果都留存。执行超时先查询任务状态及对象当前值，再决定是否重试。 [ServiceNow Event Management](https://www.servicenow.com/docs/r/it-operations-management/event-management/c_EM.html) · [AWX 工作流审批](https://docs.ansible.com/projects/awx/en/24.6.1/userguide/workflow_templates.html) |

映射采用“业务对象令牌 → 服务实例 → 主机和访问路径 → 存储对象 ID”，每条关系记录来源、有效时间和主备角色。对比时保留事件发生时间、采集延迟和单位。共享池、匿名卷名或相近时间只能提供线索，必须用访问路径、变更记录或对照探针补证。应用及基础设施标签可汇总展示，交易、订单和医疗标识使用权限受控的令牌。

### 单次事件的执行流

![从业务报障到工单关闭，含补证、审批、原生执行和复测失败分支](figures/integrated-incident-flow.svg)

1. **触发。** 登记受影响业务、阈值或完结条件、对象和时间窗。例行维护开始前也可用同一入口检查工作区余量、备端故障域和接管条件。
2. **定界。** 确定性规则先验证快照或备份可用、对象映射、读写与主备状态，再允许模型排序候选原因。输出工单应包含原始信号、影响范围、反证、缺项和下一位责任人。证据不齐就发补证任务，并保留现场处置入口。
3. **行动。** 白名单只读探针可直接触发。切换、恢复、扩容和受监管的重放通过客户审批，执行方核对目标对象、当前状态、幂等标识和回退条件，再调用已验证的原生能力。遇执行超时、角色冲突或条件变化时查原设备任务并升级。
4. **复测。** 设备组检查访问及保护状态，业务组确认原流程可用、积压已处理或被安全接管。复测失败，事件保持打开并流入恢复预案。复测通过，业务完成时刻、原生任务和复测证据回写到同一工单。

**可复现的工具验证。** 以 NetApp Active IQ Unified Manager 的卷容量示例为起点，使用公开工作流获取事件及卷名，查询集群和卷标识，经网关读写目标卷并凭作业 ID 查询结果，最后回读实际卷容量。现场增加本地层余量、保护状态和审批检查。使用该原例需验证网关启用、管理员权限及适配的 ONTAP 集群版本。设备作业成功后补测同一测试共享的读写及上层任务完成情况。确定性容量门限作为基线，预测算法追加预计触线区间与可采购提前量。本例是厂商文档演示与参考业务复测的组合。 [NetApp 容量故障排查与扩容工作流](https://docs.netapp.com/us-en/active-iq-unified-manager-918/api-automation/concept_ontap_troubleshooting_workflow.html)

### 验收口径

| 项目 | 计算和质量检查 |
|---|---|
| 业务映射覆盖率 | 已获确认的业务到存储对象链路数 ÷ 范围内待验证链路数。单列无映射、过期以及主备路径不全的链路。 |
| 首次定界准确率和耗时 | 与复盘责任域一致的首次定界数 ÷ 有复盘标签的已定界事件数。同步报拒判数、全量覆盖率以及从告警到证据充分时刻的 P50/P95，避免只统计好做的事件。 |
| 告警合并与漏派 | 报原始事件、合并后告警和应派事件三种分母。关键事故用真实复盘及信号缺失场景复核漏派、错派。 |
| 容量有效提前量 | 从首条正确且可执行的预警到实际触线的时间，和实际维护或扩容所需时间比较。按站点、工作日/批次变化及触线与否报误差、覆盖和误报。 |
| 恢复点、恢复时间与业务验证 | 中断时刻减最近可验证的业务恢复点，得到与 RPO 目标比较的时间窗口。按关键业务记录对账，确认实际缺失和重复。分别报设备恢复、业务复测通过和积压收敛的时刻，按约定的业务恢复口径与 RTO 目标比较。 |
| 自动处置成功率 | 设备和业务两侧都通过的自动执行事件数 ÷ 已自动执行事件数。同步报自动处理覆盖、回退、人工接管和超出授权的请求。 |

**上线顺序。** 先按上述字段用现网规则和人工工单做基线，再将模型放到影子运行，使用同一批有效正例、非存储故障、证据冲突和信号缺失事件对照。验证完成后先开放低风险只读动作，明确可审批的执行范围。首批选择制造供料的维护容量、金融结算积压或运营商账单连续性中的一个，验收完整的业务对象和工单链。具体门限由客户业务承诺、历史分布与恢复目标给定。
