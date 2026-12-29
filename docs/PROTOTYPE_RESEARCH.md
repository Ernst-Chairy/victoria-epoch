# 从史料到一个可复核的游戏事件

> 此文保留早期预研判断。17:36 后制作人已明确授权第一版实际开发，已取得公开的 1.15.3 导出接口资料并编写候选脚本。最新状态和验收见 [Alpha 候选版](PROTOTYPE_ALPHA.md)；仍未实机运行。

**2026-12-29 · 预研笔记，不是已实现功能。** 目标为制作人先前报告的 Victoria 3 1.15.3，发行商公布原版校验码 c055（本机实际校验码、DLC 和同版脚本接口仍待验证）。现有独立历史图谱是 [Victoria Epoch Atlas](https://epoch.light-year.space/)，它是史料阅读入口，不等同于游戏 Mod。

## 1. 现有证据与当前边界

制作人已经报告：启动器可以识别空 `test` Mod、加入并启用播放集、进入游戏正常。这意味着基础容器的加载已获用户报告支持；尚不能证明仓库中的任何事件、人物作用域、GUI、存档或强制历史节点机制正确。仓库仍以文档为主，不能把空 Mod 叫做可玩原型。

| 资料 | 本轮复核到的内容 | 不能据此断言 |
| --- | --- | --- |
| [Paradox Dev Diary #60: Modding](https://www.paradoxinteractive.com/games/victoria-3/news/victoria-3-dev-diary-60-modding)（2022-09-28） | 官方说明了启动器创建的 `.metadata/metadata.json`、按原版资源路径组织 Mod、在调试模式查看错误日志；最后建议小规模事件、日志条目和人物扩展。 | 2022 年的示例不能代替 1.15.3 的具体脚本签名或现有文件路径。 |
| [Paradox Dev Diary #52: Player Objectives](https://www.paradoxinteractive.com/games/victoria-3/news/dev-diary-52-player-objectives)（2022-06-29） | 官方说明 Objectives 可按条件及前置任务安排 Journal Entries，并可组织长期叙事。 | 不能推出角色能接管原版国家控制、严格阻止原版 UI 操作或保证某日期的继承。 |
| [Paradox 1.2 更新开发日志 #78](https://www.paradoxinteractive.com/games/victoria-3/news/dev-diary-78-update-1-2-changelog) | 官方更新曾增加部分脚本化 UI 和 Journal Entry 按钮能力，作为未来读档与角色限制实验的线索。 | 旧日志中的脚本触发与效果必须按当前版本重新核对。 |
| [Victoria 3 Wiki](https://vic3.paradoxwikis.com/Modding) | 本轮直接访问未取得页面内容；社区镜像只是后续寻找文档的入口。本笔记没有将镜像作为 1.15.3 可用性的依据。 | 不能报告已验证 Wiki 最新内容。 |

## 2. 先验证“读到一条历史内容”，而非一开始控制历史

此前路线图选择 **1836 年英国、1837 年王位交接** 作为最小角色原型。保留该假设，但把第一个实验进一步缩小：先确认一个独立命名空间的、非破坏性的历史说明事件或日志条目能在本地 1.15.3 被读取、正常显示本地化，并只产生一次明确的可识别结果。未得到可靠的同版原版实例之前，不提交可执行脚本。

| 步骤 | 需具备的输入 | 可接受的结果 | 要记录的失败 |
| --- | --- | --- | --- |
| A：基线 | 原版、已有空 Mod、同版游戏版本与校验码 | 两个环境均能启动；用户报告空 Mod 成功，但需记录实际对照信息 | 启动失败、DLC 差异、原版已有错误 |
| B：一个可见内容 | 同版真实原版事件或 Journal Entry 结构、中文/英文 localization 的必要最小结构；仅引用必要字段，不把原版资产提交到项目 | 独立测试 Mod 显示独特标题，历史说明能阅读；原版不受修改 | 内容未出现、定位错误、缺失本地化、已有 ID 冲突、相较基线新错误 |
| C：可重复性 | B 已经运行成功；独立测试档 | 第一次显示、重复开局、保留测试档读回都可分辨；同一事件不重复生效 | 提前出现、漏显示、重复触发、读档后重复状态 |
| D：日期与继承（后续） | 看到原版 1836–1837 的真实人物、继承事件与作用域 | 日期、君主与首相角色的显示准确；先只读验证，再讨论修正 | 原版本身行为与史实不符、人物实体缺失、作用域或时钟精度不确定 |

在 C 通过之前，不建全球地图、不重做政治经济，也不尝试抑制所有原版动作。一个可读历史说明事件并不意味着角色权限系统已实现。必要时退回最小单语说明，先区分加载、事件触发和本地化问题。

## 3. 首个经核实的历史节点：王位交接

- 英国君主威廉四世去世后，维多利亚于 **1837 年 6 月 20 日**即位。英国王室[历史时间线](https://www.royal.uk/timeline-queen-victoria-and-prince-albert) 以该日为独立条目，收录维多利亚日记节选；其[人物介绍](https://www.royal.uk/encyclopedia/victoria-r-1837-1901)也确认继位时她 18 岁。
- 墨尔本勋爵 William Lamb 在 1835–1841 年任首相，见 [GOV.UK 历任首相资料](https://www.gov.uk/government/history/past-prime-ministers/william-lamb-2nd-viscount-melbourne)。该资料说明他在政治上的位置及与年轻君主的关系。1837 年王位交接不是首相任期的自动终点。
- 加冕礼在 **1838 年 6 月 28 日**；不应与 1837 年即位混为一谈，来源也是上述王室时间线。作为可读历史内容，可以先表示“君主发生变化、政府继续运转”这两个事实，而非强制覆盖原版正统继承。

**史料 → 设计卡片（尚未实装）**

| 字段 | 值 |
| --- | --- |
| 稳定历史标识（设计用，不是脚本 ID） | `gb_1837_accession` |
| 历史日期 | 1837-06-20 |
| 历史主体 | 威廉四世、维多利亚、墨尔本勋爵 |
| 硬历史约束 | 维多利亚继位；即位与加冕分别记述；首相任期不会因继位自动结束 |
| 可读内容 | 角色收到有关交接与内阁的通知；原版角色/国家可见性待测 |
| 初版选择 | 阅读、确认（不改变原版政权、人物或数值）；任何角色制约与决策后果另定 |
| 引擎映射 | 待同版本原版观察；不按中文姓名猜测游戏内部 ID |

此卡片作为史料转游戏内容的范例。后续百科条目可用同样字段提炼发生日期、主体身份、不可改变的历史事实、可体验过程及待验证接口。不要将网站的叙事素材直接当作合法的游戏代码。

## 4. 下一次实机需要什么

当制作人方便开游戏时，只需确认版本号、校验码、装载的 DLC，并按官方建议读取最小必要的调试日志摘要。先检查本地项目当前存在的原版例子和已安装测试 Mod；原版只读，保留现有文件。无需将整个游戏目录、原版素材、存档、账号信息或私人日志上传。没有可用实机前继续做史料梳理、机制取舍及小型方案，不生成大量无法验证的脚本。


## 5. 目标版本更新核对 · Version-specific research, 2026-12-29

本轮从发行商自行发布的公告确认，**1.15.3 于 2026 年 12 月 1 日发布，原版发布校验码为 `c055`**。这个值只是对照基准，不证明制作人机器上的版本、DLC 或已启用 Mod 与发布包一致。需要在启动后的同版原版和空 Mod 中分别记录实际校验码。

| 版本和一手资料 | 已确认的接口线索 | 对本项目的意义和未解决的问题 |
| --- | --- | --- |
| [1.15.0（2026-11-05，更新日志 #196）](https://store.steampowered.com/news/app/529340/view/680766201707627231)，详见发行商[公告汇总](https://steamcommunity.com/app/529340/announcements/) 的 Modding 段 | 更新加入两种一次性事件标志 `fire_only_once`、`fire_only_once_globally`，并引入可由 Journal Entry 提供信息的地图视图、条目组与条目类型上下文。 | 一次性提示很可能可以用引擎原生能力实现，而不是自行堆叠计数器。仍必须从本机 1.15.3 官方脚本样本核对字段位置、作用域、公私可见性，以及存档/读档后语义。地图视图不进入最小验证。 |
| [1.15.2（2026-11-19）](https://store.steampowered.com/news/app/529340/view/680767470935474875)，Modding 段 | 增加 `conclude_journal_entry`，用特定 outcome 结束日志条目。 | 以后可以研究将明确的历史节点结果与条目状态分开。公告不提供参数语法或 scope，暂不写调用样例，也不借此实现强制王位交接。 |
| [1.15.3（2026-12-01）](https://steamcommunity.com/games/529340/announcements/detail/680768104678034494)，亦见[公告汇总](https://steamcommunity.com/app/529340/announcements/) | 发布校验码 `c055`；新增/更改部分社会政治、企业、建筑等脚本接口。 | 固定本阶段的兼容目标，不用旧版 Wiki 例子直接推断正确签名。未在公告看到本项目需用的完整事件实现例子，因此不宣称通过当前版本验证。 |

发行商在 #196 提到社区更新的 1.15 modding digest。[社区维护的版本变更索引](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/main/1.15.0/discord.md) 明确把 Journal Entry 的 outcome 与分组插画列为迁移检查项，也单列一次性事件。它是寻找同版範例的线索，而非原版 1.15.3 的可执行规范。先在已安装游戏中只读核对，避免复制旧版的模板或大量原版资源。

### 最小实验的三个独立验收条件

| 检查 | 操作计划（尚未运行） | 预期 | 不满足时的处理 |
| --- | --- | --- | --- |
| 本地化与显示 | 从同版原版非军事、纯信息说明事件中核对最小字段；自写独立命名空间、两种语言的简短王位交接说明。 | 信息在当前语言显示，历史日期与人物正确；只读提示不改变原版人物、政党或国家值。 | 修正命名空间、标点或语言文件结构；先不加触发和日期限制。 |
| 一次性与存档 | 在独立测试档中观察同一事件首次显示，记录关闭时间；保存、读取、再次到达条件，另建新档。 | 每个测试档按约定仅显示一次；新档独立，读档不会重复。 | 区分“每国一次”与“全局一次”，仅在实际同版示例证明后决定使用哪个标志；不擅自假设名称的全部语义。 |
| Journal outcome | 仅在前两项成功后，把收束状态与信息内容分离成新的实验；查证 `conclude_journal_entry` 参数、条目分组和 outcome 的实际语法。 | 可观察已结束与尚未结束两个状态；不改变原版王位和内阁。 | 保留只读事件，日志验证列为后续，不能因技术不明而强制改造整个英国政治系统。 |

**English summary.** The publisher's 1 December 2026 hotfix identifies vanilla 1.15.3 as checksum `c055`. The 1.15 release added native one-time event flags; the 1.15.2 notes introduced a named effect for concluding a journal entry with a specified outcome. These are version-specific capabilities, not verified script syntax. Validate a harmless, independently authored bilingual accession notice in an isolated save before introducing a journal lifecycle, date gating, or character restrictions. Record clean-game and test-mod results separately. No executable game content has been added, and no original game asset, installation path, save, or account information is published.
