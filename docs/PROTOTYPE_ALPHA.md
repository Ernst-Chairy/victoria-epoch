# 第一版实验 · The Crown and the Cabinet

**0.1.0-alpha.1，目标 Victoria 3 1.15.3；可执行脚本候选版，尚未进行游戏实机测试。**

2026-12-30制作人确认预览版可以合并 main，且不必等待首版实机才继续开发。本文保留第一版历史记录、安装及验收；[alpha.1 构建包](https://github.com/Ernst-Chairy/victoria-epoch/actions/runs/52494815089)与后续版本应分别验证；不发布稳定版或 Steam Workshop。

2026-12-29 制作人明确要求启动真正的 Mod 第一版，不再停留在空壳和文档。此前的 1836 英国最小样本继续适用：先验证内容、选择、日期、存档，再扩展人物实际职权与强制历史事件。这不是宣布 1789 年开局已实现，也不是对游戏历史引擎的全面重写。

## 1. 从原型开始

**1836 — 王冠与内阁。** 新局中以英国玩家为触发对象。第一份档案提供墨尔本内阁或王室两个阅读视角。

**1837 — 王位交接。** 真实日期 1837-06-20 之后，依据之前选择打开不同的历史档案：内阁延续或年轻君主面对的责任。选择保留完整宪政档案或仅保留简明纪事。

**1838 — 加冕。** 真实日期 1838-06-28 之后，根据之前的档案选择交付长版或短版的结尾。每条完整路径经历三次事件；实际共有五个事件定义、四条交互路径。

| 事件 | 日期窗口（历史日期下限） | 触发逻辑 | 结果 |
| --- | --- | --- | --- |
| `epoch_gbr.1` | 1836-01-01 至 1837-06-19 | 玩家控制 GBR，首次 | Cabinet 或 Crown 阅读视角 |
| `epoch_gbr.2` | 1837-06-20 至 1838-06-27 | Cabinet 视角，首次交接档案 | Archive 或 Record |
| `epoch_gbr.3` | 同上 | Crown 视角，首次交接档案 | Archive 或 Record |
| `epoch_gbr.4` | 1838-06-28 至 1838-12-31 | Archive，交接内容已出现 | 完整宪政档案与结束记录 |
| `epoch_gbr.5` | 同上 | Record（而非 Archive），交接内容已出现 | 简明纪事与结束记录 |

每月国家脉冲只追加一个事件回调，不覆盖其他 Mod 或原版定义；因此**事件会在符合条件的月脉冲出现，不保证具体日或月初**。不为追求精确日期而根据未经验证的游戏对象强制改写人物继承。五条事件各有独立一次性标志，并在显示时设置本 Mod 的国家变量；交接、加冕使用各自的共用 seen 标志，相互排斥。选择在事件选项中写入本 Mod 的变量，下一条事件据此变化，而非固定播放三段文本。对同一玩家、同一存档的实际持久化仍须实机验证。超过窗口或缺少上阶段变量就不继续。

**当前范围：** 对玩家呈现制度差异的故事选择（不是已实现角色接管），不消耗国库、改变利益集团、政党、政权、法律或人口，不强制任何实机君主或者内阁。叙事明确采用历史回顾而不假称原版实际状态吻合。只有英国玩家触发，AI 和其他国家不应触发。没有 DLC 依赖声明，是否实际兼容不同的 DLC 组合仍须测。首次测试故意不用原版人物头像、音效、视频、地图等资源，也不复制原版文件；事件窗口默认视觉能否正常显示列入验证。

## 2. 版本依据

发行商 [1.15.3 公告](https://steamcommunity.com/games/529340/announcements/detail/680768104678034494) 的发布原版 checksum 是 `c055`。此外，发行商[1.15 更新公告](https://steamcommunity.com/app/529340/announcements/) 推荐过社区 Modding Digest；本轮取得其 **1.15.3 导出文档**，固定参考提交 [d77a1c02](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/tree/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3)。这些是公开的版本特定引擎接口证据，未在本地游戏本体执行。

| 依赖 | 证据 | 限制 |
| --- | --- | --- |
| 启动器 `.metadata/metadata.json` | [Paradox #60](https://www.paradoxinteractive.com/games/victoria-3/news/victoria-3-dev-diary-60-modding) 和 [社区模板](https://github.com/Victoria-3-Modding-Co-op/Mod-Template/blob/main/mod/.metadata/metadata.json)，与制作人上传空 Mod 元数据结构一致 | 新元数据尚未由制作人的启动器实际读取 |
| `on_monthly_pulse_country` | [1.15.3 on_actions.log](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/on_actions.log)，明确为 code-fired country scope；[on_actions 文档](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/documentation/types/on_actions.md)，追加独立子回调 | 月脉冲实际时间粒度、是否与其他事件同时出现，待实机 |
| `is_player`、`game_date`、`has_variable` | [1.15.3 triggers.log](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/triggers.log)；其中 `game_date` 文档示例沿用了旧写法，采用事件参考对实际写法的记录 | 查看游戏错误日志验证语法 |
| `set_variable`、`hidden_effect`、`custom_tooltip` | [1.15.3 effects.log](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/effects.log) | 保存、加载及 UI 提示待测试 |
| `fire_only_once` | [发行商1.15版本公告](https://steamcommunity.com/app/529340/announcements/)，[1.15变更示例](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.0/changes_features.md) | 旧参考曾说没有此参数，仅采用新版确认；另外仍保留 Mod 独立标志 |
| country_event 外围结构、namespace / option / placement、本地化编码及日期写法 | [独立 Mod 工具作者的公开结构考察](https://github.com/Autumnnus/vic3-mod-tools/blob/codex/standalone-tools/docs/reference/03-events.md)，[触发机制](https://github.com/Autumnnus/vic3-mod-tools/blob/codex/standalone-tools/docs/reference/04-event-chains-and-triggering.md) | 该作者的旧版样本不等于 1.15.3 官方引擎验证；无原版资源或文本复制 |
| Journal outcome / 角色视角系统 | [1.15 changes](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.0/types/journal_entries.md) | 本版不冒险使用新式 outcome，待第一版事件、存档跑通后优先添加 |

历史资料：
- [英国王室时间线](https://www.royal.uk/timeline-queen-victoria-and-prince-albert)，记录 1837-06-20 即位及 1838-06-28 加冕；[人物介绍](https://www.royal.uk/encyclopedia/victoria-r-1837-1901) 确认即位时年龄及政治顾问关系。
- [GOV.UK 历任首相：William Lamb](https://www.gov.uk/government/history/past-prime-ministers/william-lamb-2nd-viscount-melbourne)，1835–1841 任首相（期间的详细政治事件以后另写）。
- [UK Parliament：1832 改革法](https://www.parliament.uk/about/living-heritage/evolutionofparliament/houseofcommons/reformacts/overview/reformact1832/)，扩选举权但没有普选。没有把虚构的“档案请求”伪造为实际历史文书。

## 3. 安装与回退

1. 先确认启动器、游戏版本是 1.15.3，并记录无 Mod 时的校验码；不要更改原版游戏目录。
2. 获取本分支 CI 的 `victoria-epoch-0.1.0-alpha.1.zip`，或在仓库运行 `python scripts/test_prototype.py && python scripts/package_prototype.py` 自行生成。ZIP 只有 `victoria-epoch-preview/` 文件夹，包含隐藏的 `.metadata/`、事件、国家脉冲、中英本地化。**不是安装完整仓库，也不是安装旧的 `descriptor.mod`。**
3. 解压至用户自己的 Victoria 3 数据目录下的 `mod/`，形成 `mod/victoria-epoch-preview/.metadata/metadata.json`（Windows默认常为 Documents/Paradox Interactive/Victoria 3/mod）。如果该位置已有同名目录，不覆盖，先备份或用另一个独立目录。不要动此前的空 `test` Mod。
4. 在启动器创建一个只启用本预览版的独立播放集。新开1836英国；不要在已有长期存档安装试验版。观察首个国家月脉冲，继续到1837年6–7月、1838年6–7月。
5. 回退只需退出游戏、取消启用本独立 Mod/播放集，载入原版新档或原有未改动存档。可保留目录用于后续测试，不需要修改原版或删除既有 Mod。

## 4. 实机验收（全部待完成）

| 用例 | 可观察的结果 |
| --- | --- |
| 原版/空 Mod/预览版三个独立播放集 | 三者能进入主菜单和新局；记录版本校验码、所启用 DLC 和新增 `epoch_gbr` 错误，只提供相关脱敏摘要 |
| 中文和英文 | 首个事件标题及两个阅读视角正常，无缺失 loc；确认默认事件图像窗口不报资源错误 |
| 选择 Cabinet；另建新档选择 Crown | 1837年6月20日后第一次目标国家月脉冲出现对应档案；不得提前弹出。原版君主及内阁状态只记录，不被 Mod 强制替换 |
| Archive/Record 分支（合计四条路径） | 1838年6月28日之后收到对应完整或简明文本；重复月脉冲不再出现 |
| 存档/读档 | 首个选择后、交接事件显示未选时、已选择后以及加冕结束后分别存新测试档并读取，记录是否重复、丢失或误分支 |
| 异常及越权 | 法国玩家、AI英国、1839后、新档、不作首选、切换国家等均不得错误发出该章；多国联机不作支持结论 |
| 原版行为 | 原版1837年历史交接有无时间偏差，独立记录；本 Mod 不写原版人物、法律、财政或地图，不能将其宣称为历史强制系统 |

已执行的非实机检验：Python 解析这五条**实际源脚本**及回调文件，检查 namespace、唯一默认选项、所有中英键匹配和 BOM、仅允许本 Mod 前缀变量、无原版资源，读取实际谓词做四分支和异常/边界状态机测试，并检查导出 ZIP 内容、可重复 SHA256。模拟读档只检验抽象标志序列，与 Jomini 的真实读档及事件排程完全不同。CI 通过只证明这些静态/模型检查通过，**不能替代游戏启动或实机结果**。

下一版依制作人12月30日确认可继续独立研发；[alpha.2](PROTOTYPE_ALPHA2.md) 以独立 Journal Entry 显示阅读状态和结局，保留本章五条原脚本。人物实际作用域与请求权限、原版操作和角色继承的干预仍须后续验证；正式发布需独立实机审查。
