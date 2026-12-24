# 开发记录

## 2026-12-24 · 空 Mod 启动基线通过

- **依据**：制作人确认测试结果：启动器能看到 `test`；能加入 Playset 并启用；启用后游戏正常启动。
- **结果**：空 Mod 的启动器识别、播放集启用和游戏启动三项检查均通过。
- **边界**：该测试没有自定义脚本或事件，因此不能证明脚本解析、事件触发、本地化或人物系统可用。主菜单版本/校验码、游戏平台、DLC 和启动器版本仍待核对。
- **状态**：[环境基线](ENVIRONMENT_BASELINE.md)更新为“空 Mod 启动基线通过；脚本加载尚未验证”。
- **下一步**：记录游戏主菜单版本和校验码；随后添加最小可见自定义事件，分别测试脚本解析、触发和本地化。

## 2026-12-24 · 本地 Mod 元数据结构核验

- **依据**：制作人提供的 `test` 目录截图及上传的 `.metadata/metadata.json`。
- **观察**：`test` 根目录仅显示 `.metadata` 文件夹；其中包含 `metadata.json`。JSON 的 `name` 为 `test`，ID、版本、支持游戏版本、简介为空字符串，标签和依赖关系为空数组，多人同步标记为 `true`。
- **判断**：这符合 Victoria 3 启动器创建空 Mod 的常见元数据结构。Victoria 3 使用 `.metadata/metadata.json`；不应把其他 Paradox 游戏的根目录 `descriptor.mod` 要求套用过来。
- **纠正**：先前环境文档和 README 中要求检查/保留本地 `descriptor.mod` 的表述不适用于 Victoria 3，已在本分支修正。仓库根部的 `descriptor.mod` 暂不作为本地 Mod 必需文件。
- **状态**：元数据结构已确认；播放集识别、启用和游戏加载尚未实测。
- **下一步**：在 Paradox Launcher 的 Mods / Playsets 中确认 `test` 是否可见，加入测试播放集并启用，启动游戏后提供主菜单版本/校验码和错误情况。

## 2026-12-24 · 本地环境基线登记

- **依据**：制作人确认游戏版本为 Victoria 3 1.15.3；原先报告本地空 Mod 目录只有一个空文件夹。
- **证据状态更新**：现已取得截图和 `.metadata/metadata.json`，确认本地目录末端为 `mod/test`，且其根目录有 `.metadata/metadata.json`。游戏版本仍为制作人口述，主菜单版本/校验码、游戏平台、DLC 和启动器版本尚未核对。
- **变更**：新增并更新 [环境基线](ENVIRONMENT_BASELINE.md)，记录实际元数据字段和待验证事项；更新 README 与技术预研中的 Victoria 3 Mod 元数据说明。
- **下一步**：在 Paradox Launcher 的 Mods / Playsets 中确认 `test` 是否可见，加入测试播放集并启用，启动游戏后提供主菜单版本/校验码和错误情况。
- **分支**：本记录位于 `docs/record-vic3-1.15.3-environment`，等待审阅；不合并主线。

## 2026-12-24 · 项目初始化与第一轮预研

- **依据**：制作人提供的 Initial Project Brief §1–15。范围限文档、架构建议和可行性分析。
- **仓库**：云端初始分支 `work` 位于 `4d6eec5`，工作区干净。核对 GitHub 后发现主线已合并 [PR #1](https://github.com/Ernst-Chairy/victoria-epoch/pull/1)。取回 `origin/main` 的 `ec3dbf8`，以此建立 `docs/epoch-foundation`。保留 LICENSE、`descriptor.mod` 及原有启动说明的内容和意图。
- **交付**：完善 README，新增 AGENTS 和十份中文文档。将制作人决策、待讨论设计、社区接口线索和实机验证要求分离。未添加游戏脚本、原版资源、依赖或启动配置。
- **调查**：核对仓库、Linux 环境和公开社区工具的固定版本文件。官方站点访问受限。已记录启动描述格式差异、人物保护和交互作用域等线索。引用和局限见[技术预研](TECHNICAL_FEASIBILITY.md)。
- **静态检查通过**：Pandoc 按 GitHub Flavored Markdown 解析和渲染 12 份文档，核对 58 处内部链接、42 处社区文件行号范围、14 项预研的字段覆盖和 Git 差异。没有可用的同版游戏环境，未验证启动、脚本、人物保护、继承或性能。没有批准新的正式设计决策。
- **下一步**：取得[同版样本](TECHNICAL_FEASIBILITY.md#t14)，确认[优先问题](OPEN_QUESTIONS.md)，再按[路线图](ROADMAP.md)安排实测。首个英国样本的史料条目仍待核验。

## 后续记录要点

按日期和任务追加。记录基线与变更、制作人依据、资料来源及版本、游戏环境与 DLC、复现步骤、预期与实际、通过和失败及未覆盖项、性能与旧档影响、待决问题和下一步。引用脱敏摘要，原始私人日志及存档留在仓库外。
