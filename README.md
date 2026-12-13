# 简单鹤（JDhe）· Rime 手机端通用方案 v9.3

> 本仓库是 **[rimeinn/rime-JDhe](https://github.com/rimeinn/rime-JDhe)**（GPL-3.0，码表作者：简单）的**移动端通用适配版**。
> 保留上游全部打字核心（9.3.0 码表、魔然 Lua 引擎、小鹤飞键、OpenCC 实时拆分），做成**不依赖任何单一客户端内置资源**的自包含方案，可导入几乎所有基于 librime 的手机输入法。

### 相对上游 rimeinn/rime-JDhe 的优化（速览）

1. **全客户端通用 · 自包含**：随包自带 `radical_pinyin` 部件拆字方案与字体，不再依赖 CyIME 内置资源；Trime/同文、小狐狸 Foxy、Hamster、iRime、fcitx5 Android 等所有 librime 客户端通用，附各端字体补丁（`clients/`）。
2. **词库清洗，修复错字抢候选**：移除 **14,111 条** PC 端 `①` 占位词条（四码首选不再被 ① 抢占，如 `marw`）；剔除 165 条残缺词条，整句库清理 152 条残缺 + 7 条大写编码，补齐 **19 组**小鹤飞键、恢复用户调频；二/三码的正规 `①` 候选位保留（`oyy → ① Ⅰ ㊀`）。
3. **分词键**：中文整句里打简词时按 Shift（映射为 `Ctrl+i`）插入 `'` 分段（`整句'简码'整句`），短段查主码表简词、长段查整句，简码不再乱蹦。
4. **English 英文方案**：连写英文自动切分（`helloworld` → `hello world`）+ 词组间自动空格，74 万词库。
5. **中英混输**：中文方案里直接打英文（≥4 字母或含大写）即出英文候选并带补充码，无需切换方案。
6. **精简桌面资产**：剔除上游桌面专用配置（`tiger.*`/`weasel.yaml`/`squirrel.yaml`/`.gram` 等），全仓单文件最大 43.6 MB，低于 GitHub 50 MB 警告线。

方案 id 仍为 `jde`、显示名「简单鹤」，打法与上游一致，老用户零学习成本。详细改动见[第六节](#六相对上游做了哪些改动)。

[![Release](https://img.shields.io/github/v/release/Ktouls/rime-JDhe-mobile?label=release)](https://github.com/Ktouls/rime-JDhe-mobile/releases)
[![License: GPL-3.0](https://img.shields.io/badge/license-GPL--3.0-blue)](LICENSE)
[![Fork of rime-JDhe](https://img.shields.io/badge/fork-rimeinn%2Frime--JDhe-informational)](https://github.com/rimeinn/rime-JDhe)

| 用途 | 链接 |
|---|---|
| 一键取方案 | 本页绿色 `Code` → `Download ZIP`（或 [Releases](https://github.com/Ktouls/rime-JDhe-mobile/releases) 的 `JDhe-mobile-v9.3.zip`） |
| CyIME 专用包 | [Releases](https://github.com/Ktouls/rime-JDhe-mobile/releases) 的 `jde-9.3.zip`（CyIME 专属，含防方框字体配置） |
| 各客户端适配 | [clients/README.md](clients/README.md) |
| CyIME 专属分支 | [`cyime`](https://github.com/Ktouls/rime-JDhe-mobile/tree/cyime)（保留旧的 CyIME 专属布局） |
| 上游原版（桌面） | [rimeinn/rime-JDhe](https://github.com/rimeinn/rime-JDhe) |

---

## 分支说明

| 分支 | 定位 |
|---|---|
| `main`（本分支） | **通用版**：面向全部手机端 Rime 客户端，方案自包含、无客户端硬依赖 |
| `cyime` | **CyIME 专属版**：旧的 CyIME 适配（顶层自带 `xime.custom.yaml`、`README_CyIME.md` 等），仅作保留 |

当前仓库从 `cyime` 分支脱离、把 `cyime` 保留为历史专属分支，`main` 在通用方向上继续开发。要回到旧的 CyIME 专属包，切到 `cyime` 分支即可。

---

## 一、支持的客户端

方案本体（方案 + 词库 + Lua + OpenCC + 字体）在所有 librime 客户端通用。按「候选注释字体」能否用方案层补丁分两类：

**注释字体补丁可直接用**（见 [clients/README.md](clients/README.md)）：
- **Trime / 同文**（Android）—— 用 `trime.custom.yaml` 的 `style/comment_font`
- **键灵 Keyspirit**（Android）—— Trime 式主题，按同文写法尝试（待实机验证）
- **CyIME**（Android）—— 用 `xime.custom.yaml` 的 `keyboard.fonts.comment_font`

**需走客户端自己的字体机制**（方案层的字体字段无效）：
- **仓输入法 Hamster**（iOS）—— 走 `.hskin` 皮肤包的 `fontFace`
- **iRime**（iOS）—— 只有全局 `style.font_name`
- **Fcitx5 for Android + Rime 插件** —— 候选栏由 fcitx5 前端绘制
- **Foxy 小狐狸**（Android，librime 1.18.0）—— 候选栏由自有前端渲染

> 说明：上面两类只是「字体」这一项的区别；**打字方案本身**（简单鹤码表、整句、拆分、反查）在这四类客户端上都是同一套，导入方式相同。

---

## 二、安装（通用步骤）

1. 下载本仓库 ZIP（或 Release 里的 `JDhe-mobile-v9.3.zip`；CyIME 用户可用 `jde-9.3.zip`）并**解压**。
2. 把解压出的**全部内容**（`*.schema.yaml`、`*.dict.yaml`、`cn_dicts/`、`lua/`、`opencc/`、`fonts/`、`other/`、`clients/`）复制到你所用客户端的 **Rime 用户目录**（不要保留 ZIP 外层文件夹，也不要只放 ZIP）。
3. 按你的客户端配置**注释字体**：见 [clients/README.md](clients/README.md)。只放对应客户端那一个补丁文件，不要把所有客户端补丁一起塞进去。
4. 在客户端里点**重新部署**。首次编译全量整句词库（约 80 MB）需数十秒，期间无进度条属正常，请勿强杀进程。
5. 在「方案列表 / 输入方案」里**只启用「简单鹤」**。`jde_fixed`、`jdh_sentence`、`jde_pinyin`、`radical_pinyin` 都是被依赖的内部方案，不要单独启用。

> `english` 是**可选的独立英文方案**（中英混输已内置在「简单鹤」中，不启用 English 也能夹英文）。需要纯英文键盘时再启用它。

**本包不含 `default.yaml`**，刻意避免覆盖各客户端的全局方案列表与开关。把「简单鹤」加入方案列表请用客户端界面设置，或在 `default.custom.yaml` 里 `patch: schema_list`。

---

## 三、拆分字体（防方框 / 防 `☒`）

拆分注释依赖 `fonts/ChaiPUA.ttf`（与 `opencc/jdh_cf.ocd2` 配套）。方案包已随附该字体；你需要做的只是告诉客户端用它——具体字段路径见 [clients/README.md](clients/README.md)。若某客户端无法指定注释字体，PUA 字根字符可能显示方框，这是前端限制，方案包无法解决。

---

## 四、日常使用速查

| 场景 | 操作 | 说明 |
|---|---|---|
| 打字 / 简拼 / 整句 | 直接输入小鹤双拼 + 形码 | 整句中补 2 位形码在形码后加 `o`，例如 `yzdmpnowfti` |
| **实时拆分开关** | 有输入时按 **`` ` ``**（实体键盘 `Ctrl+i`） | 由 `lua/chaifen_toggle.lua` 控制，候选注释在 `不拆` / `扌斥` 间切换；想默认常开可把 `jde.schema.yaml` 里 `chaifen` 的 `reset: 0` 改为 `1` |
| **分词键（简码拼接）** | 有输入时按 **Shift**（客户端需映射为 `Ctrl+i`）插入 `'` | 由 `lua/chaifen_toggle.lua` + `lua/moran_express_translator.lua` 控制：编码按 `'` 分段，短段查简词、长段查整句，拼成一个候选置顶 |
| 拼音 / 双拼反查 | **空输入**时按 **`` ` ``** 再打拼音 | 候选统一显示 `[字根·形码]` |
| 部件拆字反查 | `oiz` + 部件读音（**全拼**） | 用随包自带的 `radical_pinyin` 方案与词典，适合查生僻字（不再依赖某客户端内置词典） |
| 关闭 `⌃` 简快码提示 | 改 `jde.schema.yaml` 的 `moran:` 段 | `quick_code_indicator` 置空，或 `enable_quick_code_hint: false` |
| 造词 | 输入 `//` | 魔然 `panacea` 加词 |
| **中英混输**（简单鹤方案内） | 中文态直接打英文（≥4 字母或含大写） | 由 `melt_eng` 翻译器出英文候选并带补充码提示，如打 `hello`；短字母不触发，避免干扰拼音 |
| **English 方案** | 方案列表切到 `English` | 纯英文输入：直输 + 单词补全；连写英文（`helloworld`）自动切成 `hello world`，词组间自动空格（`english_split.lua` + `en_freq.lua`） |

---

## 五、文件清单

| 文件 / 目录 | 作用 |
|---|---|
| `jde.schema.yaml` | 主方案「简单鹤」（id `jde`，与上游同名）：9.3 固词 + 整句 + 魔然 Lua + OpenCC 拆分 + 反引号反查 + `oiz` 拆字 |
| `jde_fixed.schema.yaml` / `jde_fixed.dict.yaml` / `cn_dicts/jde/*` | 9.3.0 固定简码表（已清理四码 `①` 占位符，短码 `①` 保留） |
| `jdh_sentence.schema.yaml` / `jdh_sentence.dict.yaml` | 清洗后的全量带形码整句词库，19 组飞键规则，模块化 `import_tables` |
| `jde_pinyin.schema.yaml` / `jde.dict.yaml` | 独立拼音反查方案与单字混合反查词典 |
| `radical_pinyin.schema.yaml` / `radical_pinyin.dict.yaml` | **随包自带**的部件拆字方案与词典（源自上游），`oiz` 反查不再依赖客户端内置资源 |
| `cn_dicts/pinyin/{8105,41448,base,words,tencent,moe}.dict.yaml` | 整句模块化词库，单文件均 < 45 MB |
| `cn_dicts/my_user.dict.yaml` | 用户词组 |
| `lua/moran*.lua`、`lua/chaifen_toggle.lua`、`lua/zrmdb.txt` | 魔然核心脚本、手机端拆分开关、字根/辅码表 |
| `lua/moran_express_translator.lua`、`lua/chaifen_toggle.lua` | 魔然整句翻译器（`'` 分段拼接简词/整句）+ 拆分开关与分词键 `Shift→'` |
| `english.schema.yaml` / `english.dict.yaml` | 独立 English 方案（74 万词），连写自动切分 + 连续输入自动空格 |
| `lua/english_split.lua`、`lua/english_spacing.lua`、`lua/en_freq.lua` | 英文连写分词（词频 DP）+ 前导空格；词频表从 `english.dict.yaml` 提取 |
| `melt_eng.dict.yaml` / `melt_eng.schema.yaml`、`en_dicts/` | 简单鹤方案内的中英混输英文翻译器与词库 |
| `opencc/jdh_cf.json` / `opencc/jdh_cf.ocd2` | 官方简单鹤字根拆分词典 |
| `fonts/ChaiPUA.ttf` | 拆分字体，供各客户端按 [clients/README.md](clients/README.md) 指定 |
| `clients/` | 各手机客户端的字体/皮肤补丁与说明 |
| `other/` | 上游字根图、更新日志、容错统计等资料 |

---

## 六、相对上游做了哪些改动

**新增 / 通用化**
- 主方案 `jde` 改为**自包含**：随包自带 `radical_pinyin`（方案 + 词典），移除对 CyIME 内置资源的硬依赖，可在任意 librime 客户端部署。
- `jde_fixed`、`jdh_sentence` 改为不依赖桌面 `config_base.yaml` 的独立编译方案；`jdh_sentence` 通过 `import_tables` 复用 `cn_dicts/pinyin/*`，避开 GitHub 50 MB 单文件限制。
- 新增 `lua/chaifen_toggle.lua`（有输入按 `` ` `` 切换拆分、空输入按 `` ` `` 反查）。
- 新增**分词键**：`chaifen_toggle.lua` 输入态按 Shift（映射为 `Ctrl+i`）插入 `'`；`moran_express_translator.lua` 按 `'` 分段，短段查主码表简词、长段查整句，拼接候选置顶（简词复用本仓库 `cn_dicts/jde/`，不引入外部词库）。
- 新增 `clients/` 各端字体补丁与说明。

**清洗（手机端兼容性修复）**
- 移除 `cn_dicts/jde/` 中 **14,111 条** PC 端 `①` 占位词条（主码表 5,999 + 扩展 8,112），解决 `marw` 等四码首选被 `①` 抢占。
  - **仅限四码**：二码/三码的 `①` 是正规候选位（如 `oyy → ① Ⅰ ㊀`）。`oyy` 的 `①` 曾随批量清理丢失，已由 `tools/restore_circle_one.py` 补回；其余短码（`ck`/`ez`/`hq`/`kn` 等）的 `①` 是主动删除，不在补回范围。
- 剔除 `cn_dicts/pinyin/base.dict.yaml` 中 **165 条**无拼音残缺词条，修正 `41448` 中 `貒 tuan;UE` → `tuan;ue`。
- 整句词库清洗 **152 条**无拼音残缺词条、**7 条**大写编码混杂词条，补齐 **19 组**小鹤飞键，恢复用户调频。
- 拆分注释格式统一为 `[字根·形码]`。

**清理（桌面端专用，手机用不到）**
- 删除上游桌面入口与附属资产：`tiger.*`、`stroke.*`、`default.yaml`、`squirrel.yaml`、`weasel.yaml`、`config_*.yaml`、`*.gram`、`predict.db`、`ico/`、`pinyin.*`、`reverse_pinyin.*`、`charset.*` 及桌面 Lua 脚本（`en_dicts/`、`melt_eng.*` 最初一并移除，后为**中英混输**重新加回并精简为常用英文词表）。需要这些请用上游仓库。

**工程**
- 主方案沿用上游 id `jde` 与显示名「简单鹤」，但**同名不同内容**：本仓库的 `jde.schema.yaml` 是移动端通用入口，上游桌面版未保留。
- `.gitignore` 忽略 `*.bin`、`*.userdb/`、`build/`、`sync/`、`*.gram`、`predict.db` 等产物。
- 全仓单文件最大 43.6 MB，低于 GitHub 50 MB 警告线。

---

## 七、致谢与参考

- **码表作者「简单」** —— 简单鹤码表、字根体系与全部词库；本仓库只是它的移动端搬运与清洗。
- **[魔然 Project Moran](https://github.com/ksqsf/rime-moran)** —— 固词标记 `⌃`、出简让全、简快码提示、置顶造词、`//` 自造词等 Lua 引擎能力。
- **[rimeinn/rime-JDhe](https://github.com/rimeinn/rime-JDhe)** —— 直接上游与全部码表/桌面配置来源（GPL-3.0）。
- **[rime-ice 雾凇拼音](https://github.com/iDvel/rime-ice)** —— 「核心方案自包含 + 各客户端 custom 补丁 + 多端安装文档」的通用化做法参考。
- **客户端文档**：[Trime](https://github.com/osfans/trime/wiki)、[Hamster](https://ihsiao.com/apps/hamster/docs/)、[iRime](https://github.com/jimmy54/iRime-Resource)、[Fcitx5 Android](https://github.com/fcitx5-android/fcitx5-android)、[部件拆字](https://github.com/mirtlecn/rime_radical_pinyin)。
- 上游 README 致谢的参考方案：[雾凇拼音](https://github.com/iDvel/rime-ice)、[飞鹤快拼](https://github.com/boomker/rime-fast-xhup)、[白霜拼音](https://github.com/gaboolic/rime-frost)。

---

## 八、许可

本项目沿用上游 **GPL-3.0** 许可，见 [LICENSE](LICENSE)。分发、修改请同样遵循 GPL-3.0，并保留上游与本致谢。
