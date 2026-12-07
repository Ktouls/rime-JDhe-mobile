# 各 Rime 客户端适配说明

简单鹤**方案本体**（`*.schema.yaml`、`*.dict.yaml`、`cn_dicts/`、`lua/`、`opencc/`、字体）在所有基于 librime 的客户端上是**通用**的：方案自包含全部依赖，不依赖任何单一客户端的内置资源。

本目录只放**客户端专属的字体/皮肤补丁**。方案本身已随包附带拆分字体 `fonts/ChaiPUA.ttf`，但「候选注释用哪支字体」由**各客户端前端**决定，不在 librime 方案层统一，因此需要按客户端分别处理。

> 简单鹤用 OpenCC 在候选注释里显示字根字符（PUA 私有区）。如果这些字符显示成方框 `☒`，就是注释字体没指到 `ChaiPUA.ttf`。

## 一、注释字体字段可用（把本目录补丁放到用户目录即可）

| 客户端 | 补丁文件 | 放置位置 | 字体文件位置 |
|---|---|---|---|
| Trime / 同文 | `trime.custom.yaml` | Rime 用户目录根 | `fonts/ChaiPUA.ttf` |
| 键灵 Keyspirit | `trime.custom.yaml` | Rime 用户目录根（Trime 式主题，**待实机验证**） | `fonts/ChaiPUA.ttf` |
| CyIME | `xime.custom.yaml` | Rime 用户目录根 | `fonts/ChaiPUA.ttf` |

**Trime / 同文**：把 `trime.custom.yaml` 内容合并进你已有的 `trime.custom.yaml`（没有就直接放）。字体值只写文件名 `ChaiPUA.ttf`，不带路径。注意：若共享文件夹里也有 `fonts/`，用户目录里的字体可能不生效，二选一。

**键灵 Keyspirit**：主题结构与 Trime 兼容，按 Trime 写法尝试；该文件全文未见 `*_font` 字段，是否生效需实机部署确认。

**CyIME**：`xime.custom.yaml` 是应用层用户配置（字段级覆盖内置 `xime.yaml`），若你已有自己的版本，**只合并三行、不要整文件覆盖**。卸载重装 App 会清空它，需重新写入。

## 二、走客户端自有机制（方案层的 comment_font 字段无效）

| 客户端 | 字体机制 | 怎么做 |
|---|---|---|
| 仓输入法 Hamster (iOS) | `.hskin` 皮肤包 `fontFace` | 把 `ChaiPUA.ttf` 放进皮肤包 `fonts/`，在皮肤 `config.yaml` 顶层写 `fontFace: [{url: "ChaiPUA.ttf"}]`。这是**全局字体**，候选正文也会被换成该字体；注意 `fontWeight` 匹配，否则回退系统字体 |
| iRime (iOS) | 全局 `style.font_name` | 主题参考 Trime 但只支持部分参数，未见独立 `comment_font`。只能设全局字体名，能否指向主题内自带 TTF 未证实 |
| Fcitx5 for Android + Rime 插件 | fcitx5 前端主题 | 候选栏由 fcitx5 前端绘制，librime 的字体字段不生效；字体在 fcitx5 主题/前端设置里调 |
| Foxy 小狐狸 | 前端 `frontend/fonts`、`frontend/themes` | librime 1.18.0 内核、可装第三方方案，但候选栏由自有前端渲染，方案层字体字段不生效；需等其前端支持 |

## 三、通用说明

- **不要放 `default.yaml`**：通用版刻意不包含 `default.yaml`，避免覆盖各客户端用户的全局方案列表/开关配置。把「简单鹤」加入方案列表请用各客户端的界面设置，或在 `default.custom.yaml` 里 `patch: schema_list`。
- **字体文件始终随方案附带**在 `fonts/ChaiPUA.ttf`；上面第一、二节只是告诉客户端去哪里读它。
- 若某客户端完全无法指定注释字体，只能依赖系统 fallback；PUA 字根字符可能显示方框，这是前端限制，方案包无法解决。

来源见根 README「致谢与参考」中各客户端文档链接。
