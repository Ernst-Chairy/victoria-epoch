# 本地环境基线

**记录日期：** 2026-12-24  
**来源：** 制作人提供的 Windows 资源管理器截图及实际上传的 metadata.json。

## 已确认信息

| 项目 | 当前信息 | 证据状态 |
| --- | --- | --- |
| Victoria 3 游戏版本 | 1.15.3 | 制作人口述，尚未用主菜单截图核对 |
| 本地 Mod 目录 | `Documents/Paradox Interactive/Victoria 3/mod/test` | 截图可见路径末端；完整绝对路径沿用制作人此前提供的信息 |
| Mod 根目录内容 | 只有 `.metadata` 文件夹 | 截图已确认 |
| 元数据文件 | `.metadata/metadata.json` | 第二张截图和上传文件已确认 |
| 元数据名称 | `test` | 文件内容已确认 |
| 元数据 ID、版本、支持游戏版本、简介 | 空字符串 | 文件内容已确认 |
| tags、relationships | 空数组 | 文件内容已确认 |
| `game_custom_data.multiplayer_synchronized` | `true` | 文件内容已确认 |
| 平台、校验码、DLC、启动器版本 | 未提供 | 未知 |
| Mod 是否出现在播放集并实际加载 | 尚未测试 | 未知 |

## 当前判断

1. 这不是“什么都没有”：启动器已生成 Victoria 3 使用的 `.metadata/metadata.json`。其中 ID、版本、支持游戏版本和简介为空，符合常见的启动器空 Mod 元数据模板；暂时不需要手动填充。
2. Victoria 3 使用 `.metadata/metadata.json` 作为 Mod 元数据。不要把其他 Paradox 游戏常见的根目录 `descriptor.mod` 机制直接套用到 Victoria 3。仓库根部现有 `descriptor.mod` 是项目仓库遗留文件，不能据此要求在本地 `test` 目录创建同名文件。
3. 1.15.3 暂定为本轮目标版本。当前已确认的是 Mod 目录和元数据结构，不代表游戏已成功加载 Mod，也不代表任何脚本接口已实测。
4. 现有 `test` 目录可作为空 Mod 测试目录继续使用；不要删除或重建它，也不要覆盖启动器生成的 `.metadata`。

## 下一步采集与验证

1. 打开 Paradox Launcher 的 Mods / Playsets 页面，确认是否能看到名为 `test` 的 Mod。
2. 将 `test` 加入一个测试播放集并启用，启动游戏。
3. 记录是否出现启动错误；在主菜单核对完整版本号和校验码。
4. 如果启动器看不到 `test`，先重启启动器并重新检查目录位置，不要先手动改写 metadata。
5. 后续实际游戏内容放在 `test` 根目录下，按原版目录结构添加，例如 `events/`、`common/`、`localization/`；`.metadata` 保持原位。

不要上传游戏本体、完整原版资源、账号凭据、个人日志或存档。若日志用于排错，只需提供与 Mod 加载有关且已脱敏的片段。

## 验收标准

- `test` 能出现在启动器的 Mod 列表/播放集中。
- 能加入播放集并启用。
- 游戏能在启用该空 Mod 的情况下正常启动。
- 记录实际游戏版本、校验码、平台、DLC 和启动步骤。

以上完成前，状态保持为“Mod 元数据结构已确认，游戏加载未验证”。
