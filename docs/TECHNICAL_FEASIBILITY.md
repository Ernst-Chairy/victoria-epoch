# 第一轮技术可行性报告

**结论（2026-12-24）**：最值得先试的是在原版国家之上记录一个真实人物视角，限制本 Mod 提供的少数动作，并用一次真实交接检验存活、日期和存档。最难的是在原版发生不可逆变化之前拦截所有路径。尚无依据承诺完整接管国家操作、保证全局历史或直接重写军事指挥。

## 证据和读法

- **本地已核**：基线 `ec3dbf8` 仅有 README、LICENSE、`descriptor.mod`。本次云端 Linux x86_64 可用 Git 2.56.1、Python 3.12.14 和 Pandoc 3.1.11.1。未找到可用的 Victoria 3 安装、目标版本脚本、同版接口导出或实测存档。未启动游戏。Paradox 官网、论坛与 Wiki 在本次环境返回代理 403，未用作已核实引用。
- **社区线索**：下列链接固定到 [CWTools 配置快照](https://github.com/cwtools/cwtools-vic3-config/commit/bec10017635de6dac01525210b4c932db0ce1c40)（合并说明提到 1.15.0）与 [Tiger 快照](https://github.com/amtep/tiger/commit/a0fc9acf3ca5161d1c3c334f248d217d7f3033c2)。核对的是日志文本、规则和检查器源码。各文件更新并不同步，不能把整个快照当作某一游戏版本的接口保证。两者也可能共用上游资料。
- **技术假设**：以下方法、验证步骤与替代均为建议。所有 T 项均未在目标版本实测。难度按完整目标估算，中表示单模块可隔离试验，高表示涉及多个模块或持久状态，极高表示依赖未知拦截点、不可逆结果或大规模历史数据。未找到接口不能证明硬编码或绝对不可行。
- **证据升级**：先核对同版原版调用、导出说明与作用域，再用独立测试 Mod 做正反例和读档回归。记录版本、DLC、校验码、日志、实际状态和失败路径。只对通过的范围写“实测”。下文参考路径均是待定位的线索，相对原版 `game/` 或接口导出目录，不是已在本机找到的文件。

| 验证顺序建议 | 先回答的问题 |
| --- | --- |
| [T14](#t14) | 能否加载，能否取得可信的同版依据？ |
| [T01](#t01)–[T04](#t04)、[T11](#t11) | 人物是谁，能看什么、能做什么，换人后是否仍正确？ |
| [T06](#t06)–[T08](#t08) | 能否避免关键人物或结果在干预前已经丢失？ |
| [T05](#t05)、[T09](#t09)、[T10](#t10) | 如何减少微操又不制造第二套相互冲突的指令？ |
| [T12](#t12)、[T13](#t13) | 早期开局与长期运行的成本是否可承受？性能从首个原型开始记录。 |

## T01

**国家框架下的人物视角 · 中（受限视角），极高（原生接管）**

- **状态与证据**：社区导出将 [`is_player`](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/script-docs/triggers.log#L6522-L6526) 放在国家作用域，[`ruler`](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/script-docs/event_targets.log#L1395-L1398) 从国家指向人物。另一个 [`player` 目标](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/script-docs/event_targets.log#L794-L796) 明示只用于教程，不能据此设计通用人物控制。
- **方法与风险**：限定一个玩家国家，用稳定人物编号关联原版人物或考证过的名册。人物决定收件箱和可发请求。君主、当前人物、国家是三种不同身份，不能用改变君主来换视角。同名、流亡和重复生成可能破坏绑定。
- **所需参考**：`common/history/characters/`、`common/character_templates/`、`event_targets.log`、原版人物事件及其本地化。
- **验证**：同一国家分别显示在位者与非在位者，检查两套报告的署名、目标和权限；切换后核对国家、君主、外交和任职未被连带改变。
- **替代**：用有来源的人物档案和信件呈现视角，明确档案与原版实体之间哪些状态尚未同步。

## T02

**运行中切换身份 · 高**

- **状态与证据**：[`set_variable` 说明](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/script-docs/effects.log#L13077-L13085) 提及目标、值及期限。不能从中推断引用在人物死亡、跨国和存读档后仍有效。未验证原生玩家控制权转移。
- **方法与风险**：先做同国视角切换。撤销旧授权、失效旧请求，再按稳定编号解析新身份并重算权限。死亡后若已无法解析原人物，仍需从独立记录识别应交接的职位。
- **所需参考**：`effects.log`、`event_targets.log`、`common/on_actions/` 的死亡和任免实例、变量在原版事件间的使用、前后存档。
- **验证**：甲→乙→存读档→甲；在旧窗口未关时换人，模拟离任、死亡、空候选和同日重复通知。验证旧授权不能执行，历史状态与累计预算不重置。
- **替代**：仅在交接事件中提供固定候选人，先不做自由跨国切换。无有效候选则暂停 Mod 人物操作并记录缺口。

## T03

**按职位限制原版功能 · 极高**

- **状态与证据**：[Tiger 的规则表](https://github.com/amtep/tiger/blob/a0fc9acf3ca5161d1c3c334f248d217d7f3033c2/src/vic3/tables/rules.rs#L1-L23) 标注 1.7.1，列出特定规则。没有证据证明存在覆盖全部原版操作的统一权限入口。
- **方法与风险**：先对 Mod 动作统一复核身份、辖区和历史边界。为每个对应原版操作列出可见、可点、执行前拦截、事后可查四列。隐藏按钮挡不住其他界面、快捷键、排队动作或事件调用。
- **所需参考**：目标功能的 `gui/`、`common/scripted_rules/`、`common/laws/`、相关决议与触发条件、快捷操作和队列行为。
- **验证**：先选一项原版建设操作。用有权与无权人物分别从州面板、建筑列表、地图及实际存在的快捷入口发起，切换前排队再确认。检查队列、扣款和世界状态。只要一条路径越权，不能宣称已封锁。
- **替代**：公开逐项覆盖表，先提供受控的 Mod 操作。若只能依靠玩家自律，标为未满足严格权限，提交制作人裁决。

## T04

**通过自定义 GUI 进行人物交互 · 中至高**

- **状态与证据**：[交互规则](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/config/common/character_interactions.cwt#L12-L53) 与 [Tiger 校验器](https://github.com/amtep/tiger/blob/a0fc9acf3ca5161d1c3c334f248d217d7f3033c2/src/vic3/data/character_interactions.rs#L25-L40) 均提示目标是人物，发起方为国家。[`scripted_guis` 配置](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/config/common/scripted_guis.cwt#L47-L70) 区分显示、可用和效果。尚未核对界面绑定语法。
- **方法与风险**：先复用人物交互入口，再试一个“请求报告”按钮。另行解析代表国家发起请求的真实人物。陈旧窗口、空目标、双击以及大规模列表反复求值都是风险。
- **所需参考**：`common/character_interactions/`、`common/scripted_guis/`、`gui/` 人物面板、`data_types_gui.txt`、本地化和报错日志。
- **验证**：选择两名对象核对收件人。分别测试有效、无权、目标已死、换人后点击和双击。只允许有效请求产生一次回执。对比开关面板时的响应。
- **替代**：使用事件选项或决议发出同一请求，保留执行时复核，推迟自定义面板。

## T05

**其他部门由 AI 或脚本管理 · 高**

- **状态与证据**：[`is_ai`](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/script-docs/triggers.log#L5702-L5706) 和 [`set_strategy`](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/script-docs/effects.log#L13044-L13047) 描述国家层面，[`on_monthly_pulse_country`](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/script-docs/on_actions.log#L1211-L1213) 提供周期检查线索。均不能证明玩家国家能分部门开启 AI。
- **方法与风险**：给一个非玩家部门划定职责、额度、复核频率和升级条件。能由原版稳定处理的事务只观察，其他事项先生成建议。防止原版与脚本竞争、重复扣款或反复推翻决定。
- **所需参考**：`common/ai_strategies/`、`common/on_actions/`、政府开支效果、相关原版 AI 与玩家国家分支。
- **验证**：对照开启和关闭代理的同一存档，运行十二个月，比较每笔支出、积压、赤字时的停止行为。中途换任并读档，确认同一职责在同一时刻只有一方执行。
- **替代**：部门按定期报告提出打包建议，超限才请示。只能生成报告的事项不声称已委托执行。

## T06

**阻止重要人物随机早逝 · 极高（全路径）**

- **状态与证据**：社区导出包含人物作用域的 [`set_character_immortal`](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/script-docs/effects.log#L12762-L12765)、[`is_immortal`](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/script-docs/triggers.log#L6156-L6161)、[`is_character_alive`](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/script-docs/triggers.log#L5793-L5798)，[Tiger](https://github.com/amtep/tiger/blob/a0fc9acf3ca5161d1c3c334f248d217d7f3033c2/src/vic3/tables/effects.rs#L383-L389) 也列出保护效果。另有 [`kill_character`](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/script-docs/effects.log#L4216-L4223) 和 [死亡通知](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/script-docs/on_actions.log#L761-L763)。标记存在不证明可以拦截脚本强杀、战斗、退休或删除。
- **方法与风险**：按史实生存窗口维护保护，在史实节点解除并验证死亡与继承。先查原版是否也写该标记，避免撤掉他人保护。死亡通知可能已经晚于继承，永久保护也可能阻断正确死亡。
- **所需参考**：同版人物模板、特质、死亡和退场事件、战斗与继承链、`on_actions.log`、效果和触发导出。
- **验证**：备份测试档，分别对无保护和有保护人物测试自然风险、战斗、显式死亡、退休与流亡。记录死亡前后标记、人物存在、职务和继承顺序。跨存档检查到期解锁。未触发风险的样本记为未覆盖。
- **替代**：隔离能定位的危险事件，保留独立人物生涯记录。若原版人物已死亡，继续展示档案无法满足实体存活要求，禁止将替身冒充原人或记作通过。

## T07

**保证重大事件和结果 · 极高**

- **状态与证据**：有[法律生效](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/script-docs/effects.log#L12-L15)、[统治者变更](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/script-docs/effects.log#L12752-L12755)、[战争目标执行](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/script-docs/on_actions.log#L335-L337)、[战争结束](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/script-docs/on_actions.log#L563-L565)及[革命结束](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/script-docs/on_actions.log#L1097-L1099)线索。通知顺序、可用对象、精确日期和阻止原版结算的能力均未知。
- **方法与风险**：按[历史约束](HISTORICAL_CONSTRAINTS.md)独立检查前提、事件发生、结果和持续条件。先让原版处理已满足的部分。缺国、人物已死、提前和约、次日重算均可能让节点不可恢复。
- **所需参考**：`events/`、`common/journal_entries/`、`common/on_actions/`、法律、战争目标、外交与和平实例、日期条件。社区 [日期条目](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/script-docs/triggers.log#L4543-L4547) 标题与例句用名不同，不能照抄。
- **验证**：先验证一次有确切日期的交接。分别准备正常、缺前提、原版已完成、事件重复、跨日读档、次日覆盖场景。逐一回读实体状态。另设战争与革命专项，不能用一次继承成功外推。
- **替代**：对无法控制的节点改为受限历史章节或独立叙事，写明失去的世界状态一致性，须经制作人同意。

## T08

**固定选举胜者并保留票率变化 · 极高**

- **状态与证据**：社区资料中 [`add_momentum`](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/script-docs/effects.log#L297-L299) 和 [`election_momentum`](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/script-docs/triggers.log#L4354-L4359) 涉及竞选势头，[`set_ruling_party`](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/script-docs/effects.log#L13004-L13007) 涉及政府内的利益集团组成。未核到直接指定最终票数或胜者的可靠依据。[竞选结束通知](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/script-docs/on_actions.log#L605-L607) 也不证明此时能改票。
- **方法与风险**：逐场定义胜者判据和票率范围，先测试原版可控量和可读结果。区分得票、席次、组阁和就职。政党解散、选区规则、平票、合法性重算都可能破坏结果。
- **所需参考**：`common/parties/`、`common/laws/`、选举事件及通知、政府组成逻辑、选举与合法性 GUI、计票前后存档。
- **验证**：在临界票差、反向优势、党派变更下分别重跑；检查票率合计、制度判胜、组阁、就职与次月状态。记录原版计票和 Mod 记录是否一致。单次胜选或只改组阁均不算通过。
- **替代**：仅在历史报告中给出受约束票率，确保标注其来源。若原版胜者相反则列为冲突，不能宣称已控制实际选举。

## T09

**私人投资与建设自动化 · 高**

- **状态与证据**：社区导出区分[政府建设](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/script-docs/effects.log#L13123-L13126)与[私人出资建设](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/script-docs/effects.log#L13153-L13156)，还有[私人建设份额](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/script-docs/modifiers.log#L825-L828)及[投资池读数](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/script-docs/triggers.log#L5649-L5655)。启动一个项目不证明能指定自主投资者、产权或长期选址算法。
- **方法与风险**：先量出原版自主投资能承担的部分，按经济制度限制政府干预清单。若须补充，逐项核查谁付款、谁拥有和谁承担损失。避免挤出私人队列、重复建设和无资金开工。
- **所需参考**：`common/buildings/`、`common/building_groups/`、经济法律、生产方式、企业与产权定义、投资相关参数、队列和财政界面。
- **验证**：选择两种制度，在相同初始条件下对照一年无人干预和有限公共采购。跟踪开工、竣工、资金、所有权、政府赤字和等待时间；加入资金不足、市场短缺及读档测试。
- **替代**：保留原版私人行为，Mod 只管政府授权、预算、公共例外和统计。原版直接建设能否被禁止仍归 T03。

## T10

**军事行政和指挥重构 · 高（军政），极高（底层指挥）**

- **状态与证据**：有[编队创建](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/script-docs/effects.log#L847-L858)、[军衔](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/script-docs/effects.log#L12767-L12770)与[动员](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/script-docs/effects.log#L4297-L4300)线索。未证实能替换前线分配、寻路、战斗结算、指挥 AI 或强制和平条款。这些是优先排查的硬编码边界。
- **方法与风险**：分开军政审批、战略计划和原版实际执行。先做一条采购或动员授权，分别核对能否下令、取消、读回和防止越级。战区重组、统帅离任和战局变化可能使目标失效。
- **所需参考**：`common/commander_ranks/`、`common/commander_orders/`、`common/combat_unit_types/`、动员、编队历史、战斗条件、军事 GUI、和约事件与日志。
- **验证**：同一编队分别由部长、统帅和无权者尝试发令，加入重组、撤任、动员中读档。观察实际编队、成本和战线。另测关键战果能否维持。
- **替代**：在原版战斗之上模拟军费、军官培养、后勤和命令往来，明确哪些军令只有行政效果；战果保证另按 T07 验收。

## T11

**按人物限制信息 · 中（自有报告），极高（全界面）**

- **状态与证据**：[开局规则配置](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/config/common/game_rules.cwt#L1-L36)及 [`has_game_rule`](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/script-docs/triggers.log#L4936-L4939) 提供开关线索。尚无证据证明可全局过滤原版数据。
- **方法与风险**：独立保存报告统计时点、到达时点、范围和来源。视角只取有权收到的报告，关掉限制则显示更完整数据。不能改底层数值来伪造误差。地图、排序、提示、市场、通知和拒绝理由均可能泄露。
- **所需参考**：`common/game_rules/`、`gui/` 面板、地图与提示、消息、本地化、`data_types_gui.txt` 和相关脚本界面。
- **验证**：相同人物和情境分别以开、关两种规则开局。检查迟到报告、换人后缓存、读档、各原版入口。对照同一组可执行操作及其真实结果，要求权限不变。
- **替代**：先实现报告层的有限信息，列明仍能看到真值的入口，完整信息隔离仍属未达目标。

## T12

**增加 1789 年开局 · 极高**

- **状态与证据**：[Tiger 参数表版本](https://github.com/amtep/tiger/blob/a0fc9acf3ca5161d1c3c334f248d217d7f3033c2/src/vic3/tables/defines.rs#L14-L19) 标注 1.9.7，列有 [`NGame` 下的日期项](https://github.com/amtep/tiger/blob/a0fc9acf3ca5161d1c3c334f248d217d7f3033c2/src/vic3/tables/defines.rs#L2433-L2437)。这只提示从何处查找，不能证明能前移日期、同时提供两个开局或自动生成旧世界。
- **方法与风险**：分开验证日期能否生效、世界能否初始化、长期内容能否维护。早移 47 年会牵涉国家与疆界、人口、建筑和生产方式、技术和法律、外交、军队、人物年龄及依赖 1836 年的事件。只改日期会造成时代错置。
- **所需参考**：同版 `common/defines/`、开局选择和日期设置、`common/history/` 下各类初始化数据、`map_data/`、技术时代、初始日志条目和事件、人物出生年月。
- **验证**：独立测试 Mod 只试日期覆盖，核对新局首日、跨年、保存重载及结束日期。再做法国和一个相邻地区样本，检查所有权、人口合计、市场供给、外交关系、未出生人物和未来事件误触。另测能否保留 1836 入口。
- **替代**：日期可改但不能并存时评估单独的 1789 剧本版本；若无法可靠运行，将 1836 作为候选并以背景档案交代前史，须制作人定夺。

**工作量估算办法（建议）**：挑一个资料充分区和一个稀疏区，逐类记录查证、录入、联动修正和补丁后重验的工时。按各类地区数外推区间，另列全球外交网络、跨境市场、关键生涯和地图变动成本，避免按年份比例估算。若维持既有地图无法表达必要史实，单列地图工程。没有样本前不报人月。

## T13

**性能、存档和长期运行 · 高至极高**

- **状态与证据**：社区表同时列出[逐人物](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/script-docs/on_actions.log#L905-L907)、[逐国家和逐州周期](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/script-docs/on_actions.log#L1211-L1219)入口。调用频次、基线耗时、可接受开销均未实测。
- **方法与风险**：避免每日遍历全部人物、人口和建筑、穷举人物对、各国重复扫描全球、GUI 每帧汇总以及无限保存报告。人物全配对随人数平方增长。优先稀疏关系、当前节点索引、按需更新、错开巡检和限制存档历史长度。
- **所需参考**：原版周期调用、列表查询、GUI 计算与持久变量用例，同机器原版和 Mod 的早中晚期存档、可用的计时及错误日志。
- **验证**：同硬件、版本、DLC、速度和镜头，预热后分别运行原版、空 Mod、逐项启用的原型。每组至少三次，记录每游戏年墙钟时间中位数和范围、最慢月、界面卡顿、存读档耗时、大小与错误数。另做多国、多人和长期测试，区分调试日志开销。阈值待定。
- **替代**：先缩小国家与人物范围，减少非关键报告和巡检频率。精确日期和关键保护不能因性能而默默降级。

## T14

**开发环境、原版资料与启动格式 · 中（准备），阻塞实机结论**

- **状态与证据**：仓库的 [descriptor.mod](../descriptor.mod) 声明 Mod 版本 `0.1.0`，未指定游戏版本。[CWTools 的格式提示](https://github.com/cwtools/cwtools-vic3-config/blob/bec10017635de6dac01525210b4c932db0ce1c40/config/mod_descriptors.cwt#L1) 和 [Tiger 的加载器](https://github.com/amtep/tiger/blob/a0fc9acf3ca5161d1c3c334f248d217d7f3033c2/src/mod_metadata.rs#L1-L30) 都指向 `.metadata/metadata.json`。当前未见启动器生成样本，不能据此断言原文件有效或无效。
- **方法与风险**：保留仓库文件，建立同版空 Mod 对照。混用不同版本的描述格式、脚本示例或 DLC 可能造成未加载、重复加载、作用域错误和假阳性。
- **所需参考（按优先级）**：
  1. 游戏完整版本、主菜单校验码、平台、启动器版本、启用 DLC、其他 Mod 和测试条件。用独立目录生成的空 Mod 文件树与脱敏元数据。
  2. 同版导出的效果、触发、作用域、事件目标、周期通知和 GUI 类型，如 `effects.log`、`triggers.log`、`event_scopes.log`、`event_targets.log`、`on_actions.log`、`data_types_gui.txt`。仅提供相关条目及版本来源即可。
  3. 人物初始化、死亡、继承、人物交互、变量跨事件使用的最小原版片段和相对路径；原版与空 Mod 启动的脱敏错误日志。后续再按 T08–T12 分批补充。
- **验证**：分别启动原版和启动器生成的空 Mod，核对播放集、目录识别、实际加载记录及新增错误。再隔离测试仓库骨架，区分“列在启动器里”和“内容已生效”。获得脚本任务授权后，用一个可移除的独有可见标记做启停对照，记录结果。
- **替代**：游戏留在制作人本机，云端仅使用授权的最小参考和脱敏实测记录。未能获得资料时可继续纸面设计与静态对照，不能验收运行能力。无需上传游戏本体、完整原版资源、账号或未脱敏日志。

## 本轮边界

已核的是仓库和上述社区文件中的记录。尚无目标版已证实可用或已证实绝对不可实现的游戏功能。若证据冲突，按同版原版用例、导出和可复现运行结果复查；逐项保留适用版本及已知反例。下一步实验与停止条件见[路线图](ROADMAP.md)。
