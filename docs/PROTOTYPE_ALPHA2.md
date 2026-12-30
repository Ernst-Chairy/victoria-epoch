# 0.1.0-alpha.2 · 历史档案日志 / Dossier journal

**实验性预览，目标 Victoria 3 1.15.3。静态与抽象状态检查通过不表示游戏引擎已运行。** 本版不再新增历史事件，专注一个真实、可观察的新功能：在阅读五条既有事件定义产生的状态时，有一个可回看进度的日志。

## 2026-12-30 实机日志反馈与编码修正

制作人试运行 alpha.1 后提供启动日志，游戏已读取两个 Mod 脚本，明确警告事件与 on_action 文件缺少 UTF-8 BOM；alpha.2 的新增日志脚本亦补齐 BOM。三个脚本除 BOM 外字节不变，CI 新增全部脚本和本地化文件单一 BOM 回归检查，启动器 JSON 保留普通 UTF-8。原 alpha.1 的 chapter_complete 未读警告由 alpha.2 日志的实际条件读取解决，仍需新一轮实机确认。日志中其他与旧存档游戏规则、资源重复和原版中文本地化有关的消息未修改原版处理。用户确认在 alpha.2 修复、验证，不另起版本号；下载最新 main 构建包，勿同时启用旧包。尚未获得事件触发或日志 UI 实测结果。

制作人同时要求 Mod 封面，并明确仅安装仓库 `mod/` 内容。参照 [Victoria 3 Modding Co-op 模板固定提交](https://github.com/Victoria-3-Modding-Co-op/Mod-Template/tree/317ed30aa0cee6b655cc2c89fa1ec495aed6c70c/mod)，两种尺寸的原创封面分别位于 `mod/thumbnail.png`（512×512）、`mod/.metadata/thumbnail.png`（600×333），元数据 picture 指向 mod 根缩略图。包内包括两图且无仓库外层文件；未实际启动验证缩略图显示，也没有发布 Steam Workshop。游戏正文维持独立原生中文与英文词条，所有事件、选择、提示和日志键均成对验证；启动器元数据用双语名称与简介（启动器能否正确显示中文仍需实机测试）。

## 2026-12-30 第二轮实机反馈：日志分组与激活说明

Alpha.2 的新启动日志不再出现本 Mod 的 UTF-8 BOM 或未读取完成标志警告，但引擎明示本日志必须属于组，并且缺少激活说明触发器。在现有 1.15.0 类型参考标为可选的 group 与 1.15.3 实机检查冲突时，以后者为准。

- 将历史档案登记到现有的国家议程（National Agenda）分组，不创建或覆盖原版组；[社区框架的原版分组使用示例](https://github.com/1230james/vic3-community-mod-framework#hide-show-journal-entry-groups)明确该组名。
- 添加激活说明触发器，采用现有 1.15.3 游戏数据中常见的恒真说明模式；[1.15.3 游戏数据目录](https://vic3tabula.com/en/journal-entries)有原版日志的激活说明实例，[目标版本触发器导出](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/triggers.log)确认 always 的定义。该属性不取代原有国家、玩家、日期和变量门槛。
- 新增独立结构回归测试，两字段必须各存在且值正确；事件、回调、所有双语词条、两张封面与元数据保持原样。仍为 0.1.0-alpha.2，未运行游戏。旧存档的其他游戏规则引用、原版贴图/本地化消息不由本 Mod 引入；不删除存档或更改原版。下一次以新档读取的实际日志为准。

## 实现边界

- `mod/common/journal_entries/epoch_gbr_journal.txt`：新的国家语境日志 `je_epoch_gbr_crown_and_cabinet`，仅 GBR 玩家、1836–1838 年；尚未显示开场的晚期开局不主动展开。既有开场标志可用于显示未完成的阅读记录，但旧档迁移**未实机验证**。
- 仅使用 alpha.1 已写入的八组状态标志进行状态选择，动态 `status_desc` 显示等待、未选和已选状态；不用不确定的脚本化数值进度条，不从日志触发任何额外事件。
- 以 1.15 的 `outcome` 结构表达完成和日期过期（两个 `effect` 都为空）。完成后不主动再次显示；逾期不补播；国家切换不转移，玩家身份失去时可撤回到非活跃状态。真实引擎中的显示、刷新、撤回及再次激活语义仍须验证。
- 日志不写国家变量、经济、人物、法律、政党或权益，不改变英国王位继承。原事件文件、月度国家回调与中英旧词条保留逐字相同。

| Alpha.1 实际标志 | 日志预期文本 |
| --- | --- |
| 无 | 0 / 3，等待第一次阅读 |
| intro_seen，不含视角 | 选择内阁或王室 |
| path_cabinet / path_crown | 1 / 3，等待交接档案 |
| accession_seen，不含档案选择 | 已展开第二份，选择完整或简明 |
| archive_requested / record_only | 2 / 3，等待加冕档案 |
| coronation_seen 未确认 | 已展开第三份，等待确认 |
| chapter_complete | 完成结局；无额外奖励 |
| 1839-01-01 且未完成 | 窗口结束结局；无追加事件 |

## 版本证据

- [1.15.0 Journal Entry schema，固定提交 d77a1c02](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.0/types/journal_entries.md)：国家语境、可选 group、is_shown_when_inactive / possible、reason、status_desc、can_deactivate、两个 outcome 的触发及空效果。1.15 的旧 complete/on_complete、fail/on_fail 已不适用；不采用旧版示例。此文件是社区公开版本参考，不是本地游戏运行结果。
- [1.15.3 triggers.log](https://github.com/Victoria-3-Modding-Co-op/Modding-Digests/blob/d77a1c02e69ce377d9d2a613118f5b29c266a165/1.15.3/docs/triggers.log)：实际目标版本导出谓词；延续 alpha.1 Player/Country/日期/变量的明确限制。1.15.3 的独立 journal_entries 类型说明路径不可得，因此关于 UI 结构采用 1.15.0 的说明而非声称取得 1.15.3 游戏实例。

## 安装和验收

从 [Actions](https://github.com/Ernst-Chairy/victoria-epoch/actions/workflows/prototype-check.yml) 对应 alpha.2 成功构建取得 ZIP。或执行 `python scripts/test_prototype.py && python scripts/package_prototype.py`。压缩包内只有 `victoria-epoch-preview/` 的十个实际 Mod 文件（含两张封面）；版本为 0.1.0-alpha.2，仍沿用原 Mod ID。**勿覆盖原 alpha.1 测试目录；不要将两个相同 ID 的版本同时启用。** 可暂移旧目录到游戏 Mod 路径外备份；独立播放集及新档，保留 alpha.1 [已生成构建](https://github.com/Ernst-Chairy/victoria-epoch/actions/runs/52494815089)。

1. 新建 1836 英国独立测试档，观察日志是否显示、组/图标默认是否正确、中文及英文标题和进度。
2. 执行四条事件路径，分别在事件未选、选后、下一历史日期前后观察日志。如果出现早/重复事件、显示错误或日志不随选择更新，记录日期与带 `epoch_gbr` / `je_epoch_gbr` 的脱敏错误日志。
3. 确认完成后归档、无额外收益，过期后不重新播放；若国家切换/非英国玩家，记录日志的撤回和可见性。不要在重要存档测试。
4. 若 alpha.1 已能运行，使用**复制的测试存档**探索升级到 alpha.2；这不是已承诺的跨版本兼容功能。
5. 若日志语法无效但 alpha.1 事件可用，回退 alpha.1 原有 ZIP；不覆盖任何原版游戏与私人存档。

**本地自动验证**：十项测试包括对实际源代码结构、精确中英键和 BOM 的验证，四条分支的逐次标志与日志状态映射、英国玩家及日期门槛、逾期和完成结局、包内容与确定性 SHA256。该 Python 模型不是 Jomini 解释器，不证明 UI、实际脚本排程、跨版本存档或运行兼容。下一轮应根据实机反馈再推进人物真实权限与角色扮演，而非把阅读日志当作角色接管系统。
