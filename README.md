# Victoria Epoch

A Victoria 3 mod focused on historical simulation.

**Project Epoch** 是个人长期维护的《Victoria 3》历史模拟 Mod，正式名称待定。玩家以真实人物的身份，在当时的制度下行使有限职权。重大历史结果固定，玩家可以改变的是参与过程和部分执行细节。

**当前处于概念设计和技术预研阶段。** 仓库已有启动描述文件和设计文档，尚无可玩的历史剧本，也未通过游戏加载测试。1789 年是优先设计目标，1836 年可用于验证机制，1936 年是暂定终点。

## 从哪里读起

| 想了解的内容 | 文档 |
| --- | --- |
| 项目为何而做，哪些原则不能变 | [项目愿景](docs/PROJECT_VISION.md) · [已确认决策](docs/DECISIONS.md) |
| 玩家做什么，谁能做决定 | [整体设计](docs/GAME_DESIGN.md) · [人物与权力](docs/CHARACTER_SYSTEM.md) |
| 如何判定历史偏离 | [历史约束](docs/HISTORICAL_CONSTRAINTS.md) |
| 引擎可能支持什么，还要查什么 | [14 项技术预研](docs/TECHNICAL_FEASIBILITY.md) · [建议架构](docs/ARCHITECTURE.md) |
| 本地游戏环境和加载验证 | [环境基线](docs/ENVIRONMENT_BASELINE.md) |
| 下个原型和待定事项 | [路线图](docs/ROADMAP.md) · [开放问题](docs/OPEN_QUESTIONS.md) |
| 开发规则和变更历史 | [协作规范](AGENTS.md) · [开发记录](docs/DEVELOPMENT_LOG.md) |

## Getting started

阅读和维护文档无需安装游戏。准备进行本地验证时，请先记录游戏版本、校验码、DLC 和启动器版本。以下保留原仓库的启动思路，具体格式待核对。

1. 用 Victoria 3 启动器创建名为 **Victoria Epoch** 的独立本地 Mod。以启动器生成的目录和文件为对照，保留备份，勿覆盖现有作品或修改游戏安装目录。
2. 仓库根目录是 Mod 源目录。原说明将仓库内容复制到本地 Mod 目录，保留根部的 `descriptor.mod`。现有描述中的 `0.1.0` 是 Mod 版本。社区资料另指向 `.metadata/metadata.json`，请先按[元数据核查步骤](docs/TECHNICAL_FEASIBILITY.md#t14)验证，避免混用或覆盖生成文件。
3. 后续按目标版本的实际结构组织 `common/`、`events/` 和 `localization/` 等内容。原计划在确定目标版本后填写 `descriptor.mod` 的 `supported_version`，具体字段以核查结果为准。只复制运行所需内容，排除 Git 目录和开发资料。

仓库保留 [MIT 许可证](LICENSE)。原版游戏文件不随项目分发。
