# lara-fonts-ios27

> **⚠️ 仅在 iPhone 16 Pro / iOS 27.0.1 上试验过。** 其他机型、其他系统版本未验证；实验性功能，重启手机后恢复原字体。Only tested on iPhone 16 Pro + iOS 27.0.1; other devices/versions unverified. Experimental — reboot restores the original font.

给 lara / lara-f2 的 Font Overwrite 用的中文字体仓库。

六个字体都已移植处理：子集化（GB2312 常用汉字 + 英文 + 拼音 + 标点符号）并改成 SFUI 内部名，覆写 `/System/Library/Fonts/Core/SFUI.ttf` 后英文和中文一起换。

- **霞鹜文楷 LXGW WenKai** — 楷体风，阅读感好
- **得意黑 Smiley Sans** — 粗斜黑体，标题感强
- **思源黑体 Noto Sans SC** — 接近苹方的稳妥选择
- **思源宋体 Noto Serif SC** — 衬线宋体，书卷气（v1.5.0 新增）
- **站酷快乐体 ZCOOL KuaiLe** — 圆润活泼，趣味感（v1.5.0 新增）
- **马善政 Ma Shan Zheng** — 行楷书法体（v1.5.0 新增）

![样张](specimen.png)

## 用法

1. 装 lara-f2（iOS 27）或 lara（iOS 17–18.7.1 / 26.0.x），跑完初始化。
2. Tweaks → Font Overwrite → 右上角盒子图标 → 添加仓库：
   `https://raw.githubusercontent.com/asac123/lara-fonts-ios27/main/fonts.json`
3. 点字体应用，再点 Respring。

也可以直接下载 `fonts/` 里的 .ttf，在 Font Overwrite 里 Import Font 导入。

## v1.5.0 新增三款字体（思源宋体 / 站酷快乐体 / 马善政）

新增三款开源字体（均为 SIL OFL 1.1），风格与原三款拉开：衬线宋体、圆润快乐体、行楷书法体。每款按现行全局包规格制作：

- ①Standard：GB2312 汉字 + 英语/拼音/符号全覆盖（cmap 9136，与原三款一致），UPM 2048，尾部补零等长填充到 7,872,452 字节。
- ②Italic子集 / ③Mono子集：拉丁+拼音+符号子集（Italic 约 295–332KB、Mono 约 160–190KB），真斜切 / 等宽 1229。
- 苹方槽：`NotoSerifSC-PingFangUI.ttc` / `ZCOOLKuaiLe-PingFangUI.ttc` / `MaShanZheng-PingFangUI.ttc`（21 face，Custom Overwrite 用）。
- 锁屏时钟候选：每款 6 个（LockClock / SFUIRounded / SFUISoft / ADTNumeric / SFCompact / SFCompactRounded），数字等宽。
- `fonts.json` 新增 9 条（每款三槽位），仓库列表直接点①Standard 应用，②③导入后选槽，顺序同下。缺字形（拼音声调等）由 Fira Sans 补齐。
- ⚠️ 仅在 iPhone 16 Pro / iOS 27.0.1 规格下制作，未真机验证；实验性，重启恢复。

## v1.3.2 全局补齐（Italic/Mono 子集 + 锁屏时钟）

实测 iPhone 16 Pro / iOS 27.0.1 目标文件大小：`SFUIItalic.ttf` 约 1.1MB、`SFUIMono.ttf` 约 219KB，全量字体（2.4–4.3MB）塞不进。本版三款 ②Italic / ③Mono 同名换成子集版：拉丁+拼音+符号（Italic 约 310KB、Mono 约 172KB），不含中文，中文斜体/等宽回退 ①Standard。`fonts.json` 条目名已注明「子集」，链接不变。

**全局应用顺序（选一款风格，全部做完再 Respring）：**

1. lara-f2 先 Initialize System 成功（别先开 Cyanide，漏洞状态会互相污染）。
2. ①Standard：仓库列表点「（全局①Standard）」应用（v1.3.1 等长填充版）。
3. ②Italic子集：下载同款 `-SFUIItalic.ttf`，Import Font 导入，顶部槽位选 **Italic** 应用。⚠️ 不要在仓库列表直接点②条目，会打进 Standard 槽。
4. ③Mono子集：下载同款 `-SFUIMono.ttf`，Import Font 导入，槽位选 **Mono** 应用。同样不要在仓库列表直接点③。
5. 锁屏时钟（实验性）：下载 `fonts/LXGWClock-SFUISoft.ttc` 存到「文件」，Tweaks → System → **Custom Overwrite**，目标填 `/System/Library/Fonts/CoreUI/SFUISoft.ttc`，源选该文件，Overwrite 看 `overwrite ok`。
6. Respring，看全局与锁屏大时钟。时钟没变别重启（重启会还原已生效的全局字体），同一会话再试 `fonts/LXGWClock-ADTNumeric.ttc`，目标 `/System/Library/Fonts/Core/ADTNumeric.ttc`，Respring 再看。
7. 恢复：重启手机，全部还原；重启后需重新应用整套。

时钟 ttc 只含数字 0-9、冒号、点、空格（霞鹜文楷工程数字），name 表为推测原名，猜错只会时钟不变。⚠️ 未真机验证完整流程。

## v1.3.1 Standard 等长填充（修 lara-f2 校验失败）

lara-f2 v1.0.31 起 Font Overwrite 覆写后读回整文件与源文件严格相等才算通过；VFS 原地写页不截断，源字体比系统原字体小时读回带原字体尾部，必报「字体校验失败」。

本版三款 Standard 文件（`LXGWWenKai-SFUI.ttf` / `SmileySans-SFUI.ttf` / `NotoSansSC-SFUI.ttf`）尾部补零填充到与 iPhone 16 Pro / iOS 27.0.1 系统 `SFUI.ttf` 完全等长（7,872,452 字节），同名覆盖原文件，`fonts.json` 链接不变。字体表目录、字形、cmap 不变，补零在文件尾不影响解析。**用法不变：仓库列表重新点选①Standard 应用即可，不用手动导入。**

⚠️ 未真机验证；等长只对上述机型/系统成立，其他机型/系统原字体大小不同仍可能校验失败。Italic / Mono 已于 v1.3.2 换子集版解决。

## v1.3.0 扩大字符适配（英语 + 拼音）

三款 × 三槽位共 9 个文件同名更新，`fonts.json` 条目不变，重新应用即可。

- **拼音全表**：大小写带声调元音 āáǎà ēéěè īíǐì ōóǒò ūúǔù ǖǘǚǜ、ü、ê、ńňǹḿ 全部补齐（旧版大写声调全缺）；组合附加符号（U+0300–U+036F，覆盖 100 个）零字宽左移定位，可任意组合声调。
- **英语/拉丁扩展**：Latin Extended-A/B 全覆盖、Latin Extended Additional 255 个、IPA 音标全覆盖、希腊 121、西里尔 250；智能引号、破折号、省略号等通用标点 81 个，货币 28 个，分数/圈号 53 个，上下标 42 个，箭头 31 个，数学符号 40 个，几何/杂项符号、勾叉星等常用符号一并补齐。
- **中文标点**：补 〇〘〙〚〛〰，常用中文标点齐全。
- 缺字形从各款配对拉丁字体补（文楷 Fira Sans、得意黑 Inter ExtraBold、思源 Inter，互为兜底），斜体槽真斜切、等宽槽等宽居中，UPM 2048 度量不变。
- 汉字仍为 GB2312 6763 字：扩到 GBK 约多 1.5 万字、每文件涨约 6–8MB 且无同风格字源，生僻字继续回退苹方，不缺字。

## v1.2.0 全局覆盖（三槽位全补）

lara-f2 Font Overwrite 只有三个可覆写槽位：Standard（`SFUI.ttf`）、Italic（`SFUIItalic.ttf`）、Mono（`SFUIMono.ttf`）。v1.1.x 只补了 Standard，所以斜体、等宽（计时器/代码/部分数字）等地方没换上。本版三款风格各补齐 Italic（真斜切字形）与 Mono（拉丁/数字等宽 0.6em、汉字全角）变体，共 9 个文件。

**全局应用顺序（选一款风格，三步做完再 Respring）：**

1. 仓库列表点「（全局①Standard）」条目应用（仓库条目只能打 Standard 槽）。
2. 下载同款「-SFUIItalic.ttf」，Import Font 导入，顶部槽位选 **Italic**，点该字体应用。⚠️ 不要在仓库列表直接点②条目，那样会把斜体版打进 Standard 槽。
3. 下载同款「-SFUIMono.ttf」，Import Font 导入，槽位选 **Mono**，点该字体应用。同样不要在仓库列表直接点③条目。
4. Respring。

覆盖范围：凡系统字体（SFUI）渲染的地方——设置、控制中心、通知、桌面图标标签、App 内系统字体、斜体与等宽文本——英文、数字、中文一起换（字体内含汉字字形，不走苹方回退）。

**机制限制（lara 覆盖不到，不要硬凑）：**

- 锁屏大时钟：不在三槽位内，v1.3.2 起提供时钟 ttc 走 Custom Overwrite 实验性覆写（见上）。
- 圆体（SF Rounded）、紧凑体（SF Compact）、衬线（New York）等设计变体是独立字体文件，lara 未开放覆写，个别界面（如部分徽标、健康类 App）仍是原样。
- 明确指定苹方（PingFang）的 App/网页、键盘、Emoji 不受影响（Emoji 覆写被 lara 主动禁用防崩溃）。
- 生僻字不在 GB2312 子集内，仍回退苹方。

## v1.1.1 修复英文/数字重叠

- 根因：三款字体 UPM 为 1000，而 SFUI 及官方 larafonts 移植字体为 2048；系统按 SFUI 度量取字时拉丁/数字 advance 被缩放约一半，字母数字互相重叠（汉字走苹方回退故正常）。
- 三款整体缩放至 UPM 2048，与 SFUI 一致；行高度量随之对齐（1950/-494）。
- 英文/数字/常用标点移植合并：霞鹜文楷配 Fira Sans、得意黑配 Inter ExtraBold、思源黑体配 Inter Regular，字形与字宽一并移植并按 cap 高对齐基线。

## v1.1.0 优化（修复文字重叠/挤压）

- 按官方 larafonts 移植方法补齐 SFUI 可变字体身份表（fvar/avar/STAT/trak/meta + 空 gvar），系统按字重/光学尺寸取字时不再错位。
- 删除 GPOS/GSUB 半宽与字距挤压特性（halt/chws/palt/kern），避免中文标点和字距被压窄重叠。
- 得意黑字宽由 0.8em 归一化到全角 1.0em 并居中字形，清除误标的斜体标记（避免系统再合成斜切）。
- 三款行高度量对齐 SFUI 比例（ascent 952 / descent -241 @UPM1000），界面文字不跳行、不裁切。

## 注意

- 实验性：字体覆写靠 VFS，重启手机后恢复原字体，不会真改系统文件。
- 子集只含 GB2312 常用字，生僻字会回退苹方显示，不会缺字。
- 字体不兼容时界面文字可能乱掉，重启即可恢复。
- 中文是否全界面生效取决于系统字体回退，个别 App 可能仍显示苹方。
- 仅在 iPhone 16 Pro + iOS 27.0.1 上试验过，其他机型/系统未验证。

## 字体来源与许可

- 霞鹜文楷：https://github.com/lxgw/LxgwWenKai （SIL OFL 1.1）
- 得意黑：https://github.com/atelier-anchor/smiley-sans （SIL OFL 1.1）
- 思源黑体 / Noto Sans SC：https://github.com/google/fonts （SIL OFL 1.1）
- 思源宋体 / Noto Serif SC：https://github.com/google/fonts （SIL OFL 1.1）
- 站酷快乐体 / ZCOOL KuaiLe：https://github.com/google/fonts （SIL OFL 1.1）
- 马善政 / Ma Shan Zheng：https://github.com/google/fonts （SIL OFL 1.1）
- 拉丁/数字字形：Fira Sans（https://github.com/mozilla/Fira，SIL OFL 1.1）、Inter（https://github.com/rsms/inter，SIL OFL 1.1）

许可全文见 [OFL.txt](OFL.txt)。移植方法：fontTools 子集化 + 替换 name 表为 SFUI（.SFUI-Regular）+ 嫁接 SFUI 可变轴表。
