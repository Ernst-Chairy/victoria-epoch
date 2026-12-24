# Victoria Epoch

A Victoria 3 mod focused on historical simulation.

**Project Epoch** 是个人长期维护的《Victoria 3》历史模拟 Mod，正式名称待定。玩家以真实人物的身份，在当时的制度下行使有限职权。重大历史结果固定，玩家可以改变的是参与过程和部分执行细节。

**当前处于概念设计和技术预研阶段。** 仓库已有设计文档，尚无可玩的历史剧本，也未通过游戏加载测试。1789 年是优先设计目标，1836 年可用于验证机制，1936 年是暂定终点。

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

Victoria 3 的本地 Mod 由启动器登记。请在 Paradox Launcher 中创建本地 Mod，并保留它生成的 `.metadata/metadata.json`。不要将其他 Paradox 游戏使用的根目录 `descriptor.mod` 规则直接套用到 Victoria 3。

1. 当前测试目录为 `Documents/Paradox Interactive/Victoria 3/mod/test`。启动器生成的 `.metadata/metadata.json` 应留在该 Mod 根目录下的 `.metadata/` 文件夹中。
2. 后续游戏内容直接放在 Mod 根目录，内部路径镜像原版 `game/`，例如 `events/`、`common/`、`localization/`。不要多套一层 `game/` 文件夹。
3. 仓库根目录含有项目文档和开发资料，不应整体复制到游戏 Mod 目录。运行时文件与项目文档应分开管理；具体同步方式在首个加载测试后确定。

仓库保留 [MIT 许可证](LICENSE)。原版游戏文件不随项目分发。
