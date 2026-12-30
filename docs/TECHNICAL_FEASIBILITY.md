# T14 关键修订：Victoria 3 Mod 元数据

Victoria 3 的启动器 Mod 元数据位于 Mod 根目录下的 `.metadata/metadata.json`。Paradox 的 Modding 开发日志展示了创建 Mod 后由启动器生成该目录和文件；Victoria 3 社区 Mod 结构资料也将其列为 Mod 加载所需的元数据文件。

- [Paradox 官方 Dev Diary #60：Modding](https://www.paradoxinteractive.com/games/victoria-3/news/victoria-3-dev-diary-60-modding)
- [Victoria 3 Mod Structure 参考](https://github.com/maxzxc0110/Victoria3/blob/main/Victoria_3_Wiki/knowledge_base/09_Misc/Mod_structure.md)
- [Victoria 3 Mod Template 示例 metadata.json](https://github.com/Victoria-3-Modding-Co-op/Mod-Template/blob/main/mod/.metadata/metadata.json)

制作人提供的本地样本确认：`test/.metadata/metadata.json` 存在，`name` 为 `test`；`id`、`version`、`supported_game_version`、`short_description` 为空字符串；`tags`、`relationships` 为空数组；`game_custom_data.multiplayer_synchronized` 为 `true`。这与常见空 Mod 模板相符，不应因为这些字段为空就擅自认定文件损坏。

**重要纠正**：Victoria 3 不应按其他 Paradox 游戏的方式要求在 Mod 根目录提供 `descriptor.mod`。仓库根目录目前存在的 `descriptor.mod` 是仓库遗留文件，不应复制到本地 Victoria 3 Mod 目录作为必要条件。后续需单独决定如何整理仓库运行时文件，避免把文档、Git 元数据和开发资料复制进游戏 Mod。

制作人随后报告：空 test Mod 可在启动器中识别、加入播放集并启用，游戏可正常启动。此为用户报告，尚未独立复核版本校验码和 DLC；未验证任何游戏脚本。下一步见[初始原型研究](PROTOTYPE_RESEARCH.md)。
