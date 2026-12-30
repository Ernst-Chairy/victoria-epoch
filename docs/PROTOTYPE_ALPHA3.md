# 0.1.0-alpha.3 · 人在历史之中 / A person within history

**开发预览，不是已完成的游戏重制。目标 Victoria 3 1.15.3。**

## 本轮目标

制作人的核心设想不是扩充国家任务日志，而是还原宏观历史走向，在真实人物的位置上感受制度与个人力量的边界。Alpha.3 因此把新增功能放在**实际人物面板的互动菜单**，不新增 Journal Entry。

本轮只建立人物身份和权限制约的最小基础。玩家仍可使用原版国家界面；全面接管或封锁原版国家微操、确保全部历史战役/选举/人物生卒按史实发生，是后续重大开发，不宣称本版已实现。

## 机制与边界

| 机制 | Alpha.3 行为 |
| --- | --- |
| 选择人物 | 英国玩家可在真实、在世、归属英国且不在流亡池的历史人物菜单选择「以此历史人物为视角」。引擎 `is_historical` 判定，不凭姓名或虚构 ID。 |
| 身份存续 | 国家的 `epoch_person_focus` 记录人物句柄，人物自身持有一个无原型、无属性奖励、无自动生成、低优先级身份标记。它不是新官职或主头衔。 |
| 换人 | 由玩家显式选择另一个人物或离开；移除旧人的本 Mod 标记，不移除原版角色。 |
| 职位变化 | 当人物失去君主或政府内集团领导者身份时，原人物仍被选择，原职位特有的操作不再可用。玩家可以继续作为私人个体，也可以主动切换。 |
| 死亡 | 尝试在死亡回调清理身份；月度检查独立兜底。无有效人物引用、人物死亡、离开试验国家或该国不再由玩家控制时清除身份。没有自动指定继承人。 |
| 政治权限 | 君主：请大臣呈报政务；非君主且为当前执政利益集团领袖：起草政务备忘录；两类均不满足：留私人手记。资格在执行前再次核实，个人各行动最多一次。 |
| 历史约束 | 三种行动触发原创阅读情景，只更新该人物的私人记录标记，不授予首相、改变政策、任命、资源或事件时间。原有四条档案路径保留为辅助历史资料。 |

非君主的执政利益集团领袖不等于真正的内阁成员或首相，本版不推断历史身份。严禁用利益集团实力或随机人选冒充历史真实的首相。真实人物/职务映射需要具体时代、国家及原版数据证据，再按国家独立实现。

## 结构和证据

- 人物角色与互动分别位于 `common/character_roles`、`common/character_interactions`；共享触发器、变量与生命周期分离到 `common/scripted_triggers`、`common/scripted_effects` 和 `common/on_actions`。
- 目标版本 [1.15.3 triggers.log](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/triggers.log) 核实 `is_historical`、`is_character_alive`、`is_ruler_of_own_country`、`is_interest_group_leader`、`is_in_government`、`is_in_exile_pool`；同版 [effects.log](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/effects.log) 核实作用域变量、角色增删、事件触发和空值保护所需接口。
- [1.15.0 character_roles.md](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.0/types/character_roles.md) 证明可由脚本控制无原型角色、禁止自动生成、优先级仅影响主称号的选择。实际 1.15.3 界面和人物交互加载仍待测试。同期参考 Mod 也使用人物交互 target/actor 与角色处理，本版自行撰写所有脚本及中英文本，不转载参考包、代码或素材，也不依赖其安装。
- 历史背景：[英国政府 Melbourne 首相传记](https://www.gov.uk/government/history/past-prime-ministers/william-lamb-2nd-viscount-melbourne)、[首相制度史](https://history.blog.gov.uk/2012/01/01/the-institution-of-prime-minister/) 与 [英国议会关于王室特权的研究](https://researchbriefings.files.parliament.uk/documents/CBP-9877/CBP-9877.pdf)。1834–1835 的转变是人物与制度关系的锚点，三个私人情景不是史料引文，不假称历史人物曾说过或执行这些虚构行为。

## 安装、复验与回退

只安装最新成功构建 ZIP 内的 `victoria-epoch-preview/` 目录（18 个文件；两张封面、中英本地化全部在 mod 下）。保持游戏测试播放集隔离，旧版本移动到 Mod 路径外备份，不能同时启用同一 ID。原 Alpha.2 修复构建仍可独立下载：[Alpha.2](https://github.com/Ernst-Chairy/victoria-epoch/actions/runs/52676176106)。

1. 1836 新开英国；确认角色互动菜单上历史君主可「以此历史人物为视角」，随机人物/非英国人物不应出现，选择时保留原称号。
2. 确认君主仅可呈报政务，不能起草执政领袖备忘录；历史的执政集团领袖反之。没有该两类职权的历史人物只有私人手记。打开事件确认无政治经济后果，重复行动受限。
3. 换人并再次选回，确认旧身份标记移除、私人记录由本人保留。保存并重载同一个测试新档，确认人物引用归属正确。
4. 用既有测试历史日期观察人物失去职位或死亡。失去职位时原人留下、权限变化；死亡后须另选，不转给继任者。若即时死亡回调没清除，检查下一月维护结果。
5. 切换中英界面，核对五个操作名、状态标记和三篇原生文字。记录只包含本 Mod 命名空间的报错；保持原版和旧存档不动。

验证：10 个原版本回归测试 + 7 个针对实际新增源文件的静态/抽象模型测试。这些测试执行限定的作用域和权限模型、拒绝未知表达式、检查双语键、防止 AI/外人/随机人物选择及重复执行，并验证失权与死亡处理。**不是 Jomini 引擎执行，也不能保证用户游戏可启动、UI菜单位置、实际触发或者存档序列化。** 反馈后先修引擎问题，再逐步实现历史人物职务时间线、任期/权限及隐藏原版越权操作。
