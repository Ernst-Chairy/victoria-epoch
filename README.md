<div align="center">

# ⚜️ Victoria Epoch

**History, seen from within · 在历史之中，而不是历史之上**

*We are not the architects of history. We are the people who must live through it.*

<img src="https://raw.githubusercontent.com/Ernst-Chairy/light-year/main/home/art/epoch.webp" alt="Illustration for the Victoria Epoch historical chronicle" width="100%">

[🌍 探索历史图谱 · Explore the historical atlas](https://epoch.light-year.space/)

**Victoria 3 Mod · Historical simulation · Work in progress**

</div>

## 🕰️ 一个时代，许多人生

从旧制度的裂缝到工业革命的轰鸣，从议会中的争论到跨洋贸易、工厂与城市的兴起，近代历史不只是由胜败、领土和数字构成。它也是无数身处制度中的人，在有限的信息、权力和时间里不得不作出的选择。

**Victoria Epoch** 是一个面向 *Victoria 3* 的长期个人历史模拟 Mod 构想。它试图让玩家暂时放下操纵国家的全知视角，成为历史中的真实人物，理解一个时代的制度为何如此运转，以及个人如何在其中行动。

*Victoria Epoch is a long-term historical simulation project for Victoria 3, exploring how institutions, information and human agency shape the experience of history. Rather than rewriting the world at will, the player inhabits a historical role with limited power and imperfect knowledge.*

## 📜 从革命到世界大战前夕

独立的[历史图谱](https://epoch.light-year.space/)已经上线，以 **1789–1939** 为叙事范围，包含六个时代与中英双语历史纪事。

| Epoch | 历史主题 |
| --- | --- |
| **1789–1815** | 革命、共和国与帝国 |
| **1815–1848** | 维也纳体系、工业化与社会变迁 |
| **1848–1871** | 革命浪潮、民族国家与制度重组 |
| **1871–1914** | 工业世界、全球经济与帝国时代 |
| **1914–1919** | 战争、帝国崩解与新秩序 |
| **1919–1939** | 战后重建、危机与旧秩序的终结 |

它提供的是理解时代的阅读入口，而非已完成的游戏剧本。Mod 优先研究 1789 年开局，以 1836 年原版环境作为机制验证样本；正式范围及覆盖深度仍须实机验证。

## 🏛️ 核心理念 · Design philosophy

- **人物与权限 · Character & authority**：扮演真实历史人物。职位、任期、宪法、机构和人际关系决定能够作出的决策。
- **制度与社会 · Institutions & society**：同名法律和职务不意味着同样的权力。国家和时代之间的差异应当成为体验本身。
- **经济的自主性 · Economic agency**：商人、企业、劳动者和市场并非玩家随意点击的对象。通过预算、税收、监管和真实职权理解公共事务。
- **信息与不确定性 · Information**：报告、报纸、外交渠道与行政能力限制认知。知道一件事，不等于有权决定它。
- **历史的边界 · Historical continuity**：重要历史节点保持真实脉络；玩家的自由存在于参与过程、执行细节和有限选择之中。

*The ambition is not a limitless alternate-history sandbox, but a richer way to experience the past: history has consequences, offices have limits, and people have perspectives.*

## 🌱 当前状态 · Project status

| Milestone | Status |
| --- | --- |
| 项目愿景与设计原则 | ✓ 已形成初始设计文档 |
| 本地空 Mod 启动环境 | ✓ 制作人已报告空 Mod 启动测试成功；未验证正式游戏脚本 |
| 1789–1939 历史图谱 | ✓ [网页已发布](https://epoch.light-year.space/) |
| 1836–1838 英国历史档案候选版 | ◇ Alpha.2 档案、事件及分组修复保留 |
| 人物身份与职权原型 | ◇ 0.1.0-alpha.4：实际历史人物选择、动态职权、限期御前会见；20项静态与抽象测试通过，实机待验 |
| 角色实际权限和历史节点强制机制 | ◇ 预研中 |
| 可玩历史场景与正式 Mod 发布 | ◇ 尚未实现 |

main 已进入真实脚本阶段。Alpha.1/2 的历史档案和独立日志仍保留；**Alpha.4 继续以实际人物为核心，而不是更多日志。** 在英国的真实历史人物界面选择自己的身份，游戏角色引用随身份保存，政治行动按照人物当前职权开放，失去职位不自动换人，死亡后须另选。人物标识仅用于视角，私人行动仅记录档案或意见，不干预原版历史。新增对兰姆和皮尔的有期限会见，历史君主、实际在位、君主制、摄政、受召者身份与职务及30日冷却共同决定权限。此版本尚未限制全部原版国家界面，也不是已完成的确定性历史模拟；Alpha.3 已通过引擎加载验证；Alpha.4 的新交互仍需实机验证。

**安装预览版：** 查看 [Actions 的 Prototype static checks](https://github.com/Ernst-Chairy/victoria-epoch/actions/workflows/prototype-check.yml) 取得对应版本**最新 main 成功构建**的预览 ZIP（或运行本仓库的静态检查与打包脚本）。游戏启动目录只安装 `mod/` 的内容；仓库外层的开发文档、测试、脚本不安装。Alpha.2 的编码、日志分组和封面修复在 Alpha.4 保留；请使用最新构建。启用单一版本，勿同时安装相同 ID 的候选包。若要验证原始 alpha.1，仍可用[该次已保存的构建](https://github.com/Ernst-Chairy/victoria-epoch/actions/runs/52494815089)。详见 [Alpha.1](docs/PROTOTYPE_ALPHA.md) 、[Alpha.2 · 历史档案日志](docs/PROTOTYPE_ALPHA2.md)、[Alpha.3 · 人物身份原型](docs/PROTOTYPE_ALPHA3.md) 与 [Alpha.4 · 宫廷会见](docs/PROTOTYPE_ALPHA4.md)。

## 🗺️ 项目手记 · Project notes

- [项目愿景](docs/PROJECT_VISION.md) · [整体设计](docs/GAME_DESIGN.md) · [人物与权力](docs/CHARACTER_SYSTEM.md)
- [历史约束](docs/HISTORICAL_CONSTRAINTS.md) · [技术预研](docs/TECHNICAL_FEASIBILITY.md) · [架构](docs/ARCHITECTURE.md)
- [开发路线](docs/ROADMAP.md) · [开放问题](docs/OPEN_QUESTIONS.md) · [开发记录](docs/DEVELOPMENT_LOG.md)

独立个人项目，与 Paradox Interactive 无隶属关系。仓库采用 [MIT 许可证](LICENSE)，不分发原版游戏资源。

---

<div align="center">

*Every age leaves behind its own questions. Victoria Epoch is an attempt to listen.* 

[Light-Year Space](https://light-year.space/) · [Victoria Epoch Atlas](https://epoch.light-year.space/)

</div>
