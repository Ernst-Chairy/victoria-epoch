# Alpha.4 · 宫廷会见 / A private audience

**0.1.0-alpha.4 · Victoria 3 1.15.3 · 1836–1838**

人物是体验的主体，职位不是玩家拥有的永久权限。此版本在已通过引擎加载验证的 Alpha.3 基础上，新增一个由具体人物发起、以另一位真实历史人物为目标的交互。不增加日志任务，不改原版继承事件，不任命首相，不改变国家资源。

The protagonist is a person, not a permanent office. Alpha.4 adds an interaction between two actual historical characters rather than another journal task. It does not rewrite the vanilla succession or appoint ministers.

## 权限 / Authority

- 英国玩家必须先选择在位的真实历史君主，且国家实行君主制、无摄政。
- 威廉四世仅在 1836-01-01 至 1837-06-19 符合本会见的历史时间条件；维多利亚仅在 1837-06-20 至 1838-12-31 符合。双方还须满足实际在位条件。若原版提前或延后继承，会见暂不可用，不强制杀死、替换或任命人物。
- 打开威廉·兰姆（墨尔本勋爵）或罗伯特·皮尔的人物界面，选择“召见政界人士”。受召者必须在世、未流亡、实际属于英国且仍为利益集团领袖。
- 当前属于执政集团则呈现御前进言；否则呈现内阁之外的意见。利益集团领袖**不等于首相**。每位受召人的冷却时间独立，30 日后可再次召见。
- 执行前重复检查完整权限，弹窗选项仅用于阅读。未授予新的国家控制权；原版国家操作仍未被全面限制。

Select the actual reigning William IV or Victoria, then open the character panel of William Lamb or Robert Peel. The action depends on the live office, monarchy and regency, correct historical date, the recipient's active political leadership and a thirty-day per-recipient cooldown. The scene differs according to current participation in government. No office, law, money or historical outcome is altered.

## Evidence and limits / 依据与边界

Original installed 1.15.3 scripts were examined read-only: `common/history/characters/gbr - great britain.txt` creates actual characters from the British templates; `common/character_templates/country_gbr.txt` supplies William IV, Victoria, Lamb and Peel. Vanilla `common/journal_entries/00_victoria.txt` models William's death probabilistically and `events/victoria_events.txt` handles the succession. No vanilla or third-party code is redistributed here. The real historical accession date and offices are documented by the [Royal Household](https://www.royal.uk/encyclopedia/victoria-r-1837-1901), its [account of William IV](https://www.royal.uk/william-iv), and the UK government's biographies of [Melbourne](https://www.gov.uk/government/history/past-prime-ministers/william-lamb-2nd-viscount-melbourne) and [Peel](https://www.gov.uk/government/history/past-prime-ministers/robert-peel-2nd-baronet).

原版继承并非确定性历史日期；本版本仅限定新的会见权限，尚不实现整套历史走向锁定。两篇场景为原创虚构，不是历史人物原话。

## 安装与测试 / Installation and testing

Install only the contents of the packaged mod directory, with the existing Mod ID and one enabled version. Keep Alpha.3 as the rollback point; use a fresh 1836 Britain game, not a third-party save.

1. Normal Steam → Paradox Launcher → select only Victoria Epoch → Debug launch. Confirm version and the five Epoch person events register without new Epoch errors.
2. Select William IV; open Lamb and Peel's actual character panels. Confirm the available audience and that the scene reflects each interest group's current role.
3. Repeat immediately; confirm the recipient's cooldown prevents the second action while the other recipient remains independent. After 30 game days, verify availability again.
4. Select a non-monarch, lose the throne, introduce a regency, or test the accession boundary and 1839 expiry where practical. No audience should be authorised if the real conditions or historical interval fail.
5. Return to the character panel; confirm no office, national resource or identity was modified by reading the scene. Check save/reload only in an isolated fresh test save.

Static checks and the abstract character-state regression model pass; **actual Alpha.4 engine/UI testing is pending**. Alpha.3 was verified to load in the installed game, not to complete every character interaction.
