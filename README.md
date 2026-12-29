# lara-fonts-ios27：给 iPhone 换中文字体（大白话教程）

> **⚠️ 先说清：只在 iPhone 16 Pro / iOS 27.0.1 上试验过。** 其他机型、其他系统版本没验证过。这是实验性功能，重启手机后会恢复原字体。
> Only tested on iPhone 16 Pro + iOS 27.0.1; other devices/versions unverified. Experimental — reboot restores the original font.

## 1. 这是什么

这是一个给 lara / lara-f2 的 **Font Overwrite**（字体覆写）用的中文字体仓库。

简单说：你不用越狱，靠 lara-f2 就能把 iPhone 的系统字体换成这里的六款中文字体之一。换完之后，设置、控制中心、通知、桌面图标下面的字、很多 App 里的系统字体，中文和英文、数字会一起变成你选的那款。

![样张](specimen.png)

你需要先有：

- iOS 27 用 **lara-f2**；iOS 17–18.7.1 / 26.0.x 用 **lara**。
- 打开 lara-f2，先跑完初始化，看到 **Initialize System 成功**再继续。

> 小提醒：先让 lara-f2 初始化成功，别先开 Cyanide，两个的漏洞状态会互相污染。

## 2. 先说清三件事（最重要，看完再动手）

### ① 不用下载压缩包

最简单的方法是**加仓库**（第 3 节），在 lara-f2 里粘贴一行链接就行，不用下载 zip、不用解压、不用找文件。

### ② 一个压缩包里有多个文件，五个不要全换

如果你下载了压缩包，解压出来会有好几个文件。**不要把五个文件挨个全换上，全换会乱码。**

原因是：这些文件是给不同位置用的，不是五个都要换。普通人换全局字体，只需要其中**一个**主字体文件（名字以 `-SFUI.ttf` 结尾的那个）。其余文件是进阶补齐用的，新手跳过完全不影响换全局字体。每个文件到底干什么的，见下面「文件清单」一节，一个不漏都列了。

### ③ 乱码了别慌，重启就恢复

这个方法不会真的改掉系统文件。万一换完界面文字乱了、看不懂了，**重启手机就恢复原字体，不会把手机弄坏。**

## 3. 最简单方法：加仓库（推荐，一步步来）

1. 打开 **lara-f2**，先跑完初始化（Initialize System 成功）。
2. 点 **Tweaks → Font Overwrite**。
3. 点右上角的**盒子图标** → **添加仓库**，粘贴下面这行链接：

   `https://raw.githubusercontent.com/asac123/lara-fonts-ios27/main/fonts.json`

4. 添加好后，列表里会出现这里的字体。选一款你喜欢的，名字带「**全局①Standard**」的那个，点它应用。
5. 点 **Respring**（相当于让桌面重新加载一下）。
6. 好了，全局字体就换了。去设置、控制中心看看效果。

> 注意：列表里还有带 ②③ 的条目（Italic / Mono），**不要在仓库列表里直接点 ②③**，那样会把它们打进主字体槽位，效果不对。只点 ①Standard 就够了；想补齐 ②③ 看附录。

## 4. 手动导入方法（下载了文件的人看这里）

如果你已经下载了压缩包或单个字体文件，也可以手动导入：

1. 解压后，**只找名字以 `-SFUI.ttf` 结尾的主字体文件**，例如 `fonts/LXGWWenKai-SFUI.ttf`。其他文件先不管。
2. **Import Font 在哪：**打开 lara-f2 → **Tweaks → Font Overwrite**，在这个页面里找 **Import Font** 按钮。
3. 点 Import Font，选刚才那个 `-SFUI.ttf` 文件导入。
4. 导入后它会出现在列表里，点它应用。
5. 点 **Respring**。好了，全局字体就换了。

记住：手动导入也**只导这一个主文件**。不要把压缩包里的文件一个个全导进去全换上，那样会乱码。

## 5. 锁屏时钟（进阶，可选，新手跳过）

锁屏上那个大时钟的数字，不在上面的全局字体范围里。只换全局字体的话，锁屏时钟可能还是原样，这是正常的。

想连锁屏时钟一起换的进阶用户，可以试实验性方法（未完整真机验证，猜错只是时钟不变）：

1. 下载 `fonts/LXGWClock-SFUISoft.ttc`，存到「文件」App 里。
2. 打开 lara-f2 → **Tweaks → System → Custom Overwrite**。
3. 目标填 `/System/Library/Fonts/CoreUI/SFUISoft.ttc`，源文件选刚下载的那个，点 Overwrite，看到 `overwrite ok`。
4. 点 Respring，看锁屏大时钟变了没有。
5. 如果时钟没变，**别重启**（重启会把已经生效的全局字体也还原）。在同一次会话里再试 `fonts/LXGWClock-ADTNumeric.ttc`，目标填 `/System/Library/Fonts/Core/ADTNumeric.ttc`，Respring 后再看。

时钟文件只含数字 0–9、冒号、点、空格。恢复方法一样：重启手机，全部还原。

## 6. 常见问题

### 只换了带 `ADTNumeric` 的文件，怎么没反应？

正常。`ADTNumeric` 只是锁屏时钟的数字，不改全局字体。你要换的是主字体：加仓库点 ①Standard，或手动导入 `-SFUI.ttf` 结尾的文件（见第 3、4 节）。

### 我把五个文件全换了，现在乱码了怎么办？

别慌，**重启手机**就恢复原字体，不会坏。恢复后按第 3 节加仓库，只点一款 ①Standard 重新来。

### 重启之后字体没了？

正常。这个方法靠的是临时覆写，不真改系统文件，所以重启后恢复原样。想再用，重新打开 lara-f2 初始化，再应用一次字体、Respring 就行。

### 有些生僻字还是原来的字体？

正常。这里的字体只收了 GB2312 常用汉字（外加英文、拼音、标点符号）。生僻字不在里面时，系统会自动用苹方显示，**不会缺字、不会变方框**，只是那个字长得和周围不一样。

### 有些地方没换上？

有些位置本来就换不到：明确指定苹方的 App / 网页、键盘、Emoji 不受影响；圆体、紧凑体、衬线等设计变体是独立文件，lara 没开放覆写，个别界面仍是原样。个别 App 也可能仍显示苹方。

### 提示「字体校验失败」？

先确认你点的是最新版的 ①Standard（仓库列表重新点一次即可，不用手动导入）。等长填充是按 iPhone 16 Pro / iOS 27.0.1 的原字体大小做的，其他机型/系统原字体大小不同，仍可能校验失败。

## 文件清单：每个文件是干什么的，新手用不用管

仓库根目录有 4 个文件，`fonts/` 文件夹里有 54 个字体文件。下面全部列出，一个不漏。**新手只需要认准一类：名字以 `-SFUI.ttf` 结尾的主字体文件（6 款各 1 个），或者干脆加仓库什么文件都不下载。其余全部是进阶文件，新手不用管、不要乱换。**

### 根目录（4 个）

| 文件 | 干什么的 | 新手用不用管 |
|---|---|---|
| `README.md` | 就是你正在看的这篇教程 | 看它就行 |
| `fonts.json` | 仓库清单：加仓库时粘贴的链接指向它，lara-f2 靠它列出 6 款 × 3 槽位共 18 条字体 | 只粘贴链接，不用打开、不要改 |
| `specimen.png` | 六款字体的样张图片，教程开头那张图 | 不用管 |
| `OFL.txt` | 字体许可全文（SIL OFL 1.1） | 不用管 |

### 主字体：全局换字体就靠它（6 个，新手只用这一个）

名字以 `-SFUI.ttf` 结尾，对应 Font Overwrite 的 ①Standard 槽，换全局中文+英文+数字。加仓库点 ①Standard 用的就是它；手动导入也只导它。

| 文件 | 字体 |
|---|---|
| `fonts/LXGWWenKai-SFUI.ttf` | 霞鹜文楷 |
| `fonts/SmileySans-SFUI.ttf` | 得意黑 |
| `fonts/NotoSansSC-SFUI.ttf` | 思源黑体 |
| `fonts/NotoSerifSC-SFUI.ttf` | 思源宋体 |
| `fonts/ZCOOLKuaiLe-SFUI.ttf` | 站酷快乐体 |
| `fonts/MaShanZheng-SFUI.ttf` | 马善政 |

### 斜体 / 等宽补齐（12 个，进阶，新手不用管）

`-SFUIItalic.ttf` 是斜体槽（②Italic）文件，`-SFUIMono.ttf` 是等宽槽（③Mono，计时器/代码/部分数字）文件。它们是拉丁+拼音+符号子集，不含中文，中文回退主字体。想补齐的看附录顺序；**不要在仓库列表里直接点 ②③ 条目**，要下载后 Import Font 导入再选槽位。

- 霞鹜文楷：`fonts/LXGWWenKai-SFUIItalic.ttf`、`fonts/LXGWWenKai-SFUIMono.ttf`
- 得意黑：`fonts/SmileySans-SFUIItalic.ttf`、`fonts/SmileySans-SFUIMono.ttf`
- 思源黑体：`fonts/NotoSansSC-SFUIItalic.ttf`、`fonts/NotoSansSC-SFUIMono.ttf`
- 思源宋体：`fonts/NotoSerifSC-SFUIItalic.ttf`、`fonts/NotoSerifSC-SFUIMono.ttf`
- 站酷快乐体：`fonts/ZCOOLKuaiLe-SFUIItalic.ttf`、`fonts/ZCOOLKuaiLe-SFUIMono.ttf`
- 马善政：`fonts/MaShanZheng-SFUIItalic.ttf`、`fonts/MaShanZheng-SFUIMono.ttf`

### 苹方槽文件（5 个，进阶，新手不用管）

名字以 `-PingFangUI.ttc` 结尾，给明确指定苹方的 App/界面用的，走 Custom Overwrite 进阶覆写。注意：得意黑没有这个文件，其余五款各一个。

- `fonts/LXGWWenKai-PingFangUI.ttc`（霞鹜文楷）
- `fonts/NotoSansSC-PingFangUI.ttc`（思源黑体）
- `fonts/NotoSerifSC-PingFangUI.ttc`（思源宋体）
- `fonts/ZCOOLKuaiLe-PingFangUI.ttc`（站酷快乐体）
- `fonts/MaShanZheng-PingFangUI.ttc`（马善政）

### 锁屏时钟文件（31 个，实验性进阶，新手不用管）

名字里带 `Clock-` 的都是锁屏大时钟的数字候选文件，只含数字等少量字符，**只换它们全局字体不会变**（只换 `ADTNumeric` 没反应就是这个原因）。后缀表示它试图对准的系统时钟字体槽位：`LockClock` / `SFUIRounded` / `SFUISoft` / `ADTNumeric` / `SFCompact` / `SFCompactRounded`，一次只试一个，走 Custom Overwrite，方法见第 5 节。得意黑只有 1 个时钟文件，其余五款各 6 个。

- 霞鹜文楷（6 个）：`fonts/LXGWClock-LockClock.ttc`、`fonts/LXGWClock-SFUIRounded.ttc`、`fonts/LXGWClock-SFUISoft.ttc`、`fonts/LXGWClock-ADTNumeric.ttc`、`fonts/LXGWClock-SFCompact.ttf`、`fonts/LXGWClock-SFCompactRounded.ttf`
- 思源黑体（6 个）：`fonts/NotoSansClock-LockClock.ttc`、`fonts/NotoSansClock-SFUIRounded.ttc`、`fonts/NotoSansClock-SFUISoft.ttc`、`fonts/NotoSansClock-ADTNumeric.ttc`、`fonts/NotoSansClock-SFCompact.ttf`、`fonts/NotoSansClock-SFCompactRounded.ttf`
- 思源宋体（6 个）：`fonts/NotoSerifClock-LockClock.ttc`、`fonts/NotoSerifClock-SFUIRounded.ttc`、`fonts/NotoSerifClock-SFUISoft.ttc`、`fonts/NotoSerifClock-ADTNumeric.ttc`、`fonts/NotoSerifClock-SFCompact.ttf`、`fonts/NotoSerifClock-SFCompactRounded.ttf`
- 站酷快乐体（6 个）：`fonts/ZCOOLClock-LockClock.ttc`、`fonts/ZCOOLClock-SFUIRounded.ttc`、`fonts/ZCOOLClock-SFUISoft.ttc`、`fonts/ZCOOLClock-ADTNumeric.ttc`、`fonts/ZCOOLClock-SFCompact.ttf`、`fonts/ZCOOLClock-SFCompactRounded.ttf`
- 马善政（6 个）：`fonts/MaShanClock-LockClock.ttc`、`fonts/MaShanClock-SFUIRounded.ttc`、`fonts/MaShanClock-SFUISoft.ttc`、`fonts/MaShanClock-ADTNumeric.ttc`、`fonts/MaShanClock-SFCompact.ttf`、`fonts/MaShanClock-SFCompactRounded.ttf`
- 得意黑（1 个）：`fonts/SmileyClock-ADTNumeric.ttc`

> 教程里出现的 `/System/Library/Fonts/...` 路径（如系统原有的 `SFUI.ttf`、`SFUISoft.ttc`、`ADTNumeric.ttc`）是 iPhone 系统里原有的字体文件，不是仓库文件，不用下载；进阶覆写时把它们填作「目标」即可。

## 7. 六款字体介绍

挑一款喜欢的就行，不用全装：

- **霞鹜文楷 LXGW WenKai** — 楷体风，阅读感好，适合日常看字。
- **得意黑 Smiley Sans** — 粗斜黑体，标题感强，很醒目。
- **思源黑体 Noto Sans SC** — 接近苹方的稳妥选择，不想太花哨选它。
- **思源宋体 Noto Serif SC** — 衬线宋体，书卷气（v1.5.0 新增）。
- **站酷快乐体 ZCOOL KuaiLe** — 圆润活泼，趣味感（v1.5.0 新增）。
- **马善政 Ma Shan Zheng** — 行楷书法体（v1.5.0 新增）。

## 8. 许可与来源

六款字体都是开源字体，许可均为 SIL OFL 1.1，许可全文见 [OFL.txt](OFL.txt)。

- 霞鹜文楷：https://github.com/lxgw/LxgwWenKai
- 得意黑：https://github.com/atelier-anchor/smiley-sans
- 思源黑体 / Noto Sans SC：https://github.com/google/fonts
- 思源宋体 / Noto Serif SC：https://github.com/google/fonts
- 站酷快乐体 / ZCOOL KuaiLe：https://github.com/google/fonts
- 马善政 / Ma Shan Zheng：https://github.com/google/fonts
- 拉丁/数字字形：Fira Sans（https://github.com/mozilla/Fira）、Inter（https://github.com/rsms/inter），均为 SIL OFL 1.1

---

## 附录：技术细节和版本历史（看不懂可以跳过）

### 原理与规格

- 六个字体都已移植处理：子集化（GB2312 常用汉字 + 英文 + 拼音 + 标点符号）并改成 SFUI 内部名，覆写 `/System/Library/Fonts/Core/SFUI.ttf` 后英文和中文一起换。
- 移植方法：fontTools 子集化 + 替换 name 表为 SFUI（.SFUI-Regular）+ 嫁接 SFUI 可变轴表。
- 实验性：字体覆写靠 VFS，重启手机后恢复原字体，不会真改系统文件。字体不兼容时界面文字可能乱掉，重启即可恢复。
- 汉字为 GB2312 6763 字；扩到 GBK 约多 1.5 万字、每文件涨约 6–8MB 且无同风格字源，生僻字继续回退苹方，不缺字。

### 三个槽位（进阶补齐）

lara-f2 Font Overwrite 只有三个可覆写槽位：Standard（系统 `SFUI.ttf`）、Italic（系统 `SFUIItalic.ttf`）、Mono（系统 `SFUIMono.ttf`）。只换 Standard 时，斜体、等宽（计时器/代码/部分数字）等地方没换上。想补齐的，按顺序全部做完再 Respring：

1. ①Standard：仓库列表点「（全局①Standard）」应用。
2. ②Italic 子集：下载同款 `-SFUIItalic.ttf` 文件（见文件清单），Import Font 导入，顶部槽位选 **Italic** 应用。⚠️ 不要在仓库列表直接点 ② 条目，会打进 Standard 槽。
3. ③Mono 子集：下载同款 `-SFUIMono.ttf` 文件（见文件清单），Import Font 导入，槽位选 **Mono** 应用。同样不要在仓库列表直接点 ③。
4. Respring。

②③ 是拉丁+拼音+符号子集，不含中文，中文斜体/等宽回退 ①Standard。

### 版本历史

#### v1.5.0 新增三款字体（思源宋体 / 站酷快乐体 / 马善政）

新增三款开源字体（均为 SIL OFL 1.1），风格与原三款拉开：衬线宋体、圆润快乐体、行楷书法体。每款按现行全局包规格制作：

- ①Standard：GB2312 汉字 + 英语/拼音/符号全覆盖（cmap 9136，与原三款一致），UPM 2048，尾部补零等长填充到 7,872,452 字节。
- ②Italic 子集 / ③Mono 子集：拉丁+拼音+符号子集（Italic 约 295–332KB、Mono 约 160–190KB），真斜切 / 等宽 1229。
- 苹方槽：`fonts/NotoSerifSC-PingFangUI.ttc` / `fonts/ZCOOLKuaiLe-PingFangUI.ttc` / `fonts/MaShanZheng-PingFangUI.ttc`（21 face，Custom Overwrite 用）。
- 锁屏时钟候选：每款 6 个（LockClock / SFUIRounded / SFUISoft / ADTNumeric / SFCompact / SFCompactRounded），数字等宽，文件名见文件清单。
- `fonts.json` 新增 9 条（每款三槽位），仓库列表直接点 ①Standard 应用，②③导入后选槽。缺字形（拼音声调等）由 Fira Sans 补齐。
- ⚠️ 仅在 iPhone 16 Pro / iOS 27.0.1 规格下制作，未真机验证；实验性，重启恢复。

#### v1.3.2 全局补齐（Italic/Mono 子集 + 锁屏时钟）

实测 iPhone 16 Pro / iOS 27.0.1 目标文件大小：系统 `SFUIItalic.ttf` 约 1.1MB、系统 `SFUIMono.ttf` 约 219KB，全量字体（2.4–4.3MB）塞不进。本版三款 ②Italic / ③Mono 同名换成子集版：拉丁+拼音+符号（Italic 约 310KB、Mono 约 172KB），不含中文，中文斜体/等宽回退 ①Standard。`fonts.json` 条目名已注明「子集」，链接不变。锁屏时钟走 Custom Overwrite 实验性覆写，见第 5 节；时钟 ttc 只含数字 0-9、冒号、点、空格（霞鹜文楷工程数字），name 表为推测原名，猜错只会时钟不变。⚠️ 未真机验证完整流程。

#### v1.3.1 Standard 等长填充（修 lara-f2 校验失败）

lara-f2 v1.0.31 起 Font Overwrite 覆写后读回整文件与源文件严格相等才算通过；VFS 原地写页不截断，源字体比系统原字体小时读回带原字体尾部，必报「字体校验失败」。本版三款 Standard 文件（`fonts/LXGWWenKai-SFUI.ttf` / `fonts/SmileySans-SFUI.ttf` / `fonts/NotoSansSC-SFUI.ttf`）尾部补零填充到与 iPhone 16 Pro / iOS 27.0.1 系统 `SFUI.ttf` 完全等长（7,872,452 字节），同名覆盖原文件，`fonts.json` 链接不变。字体表目录、字形、cmap 不变，补零在文件尾不影响解析。用法不变：仓库列表重新点选 ①Standard 应用即可，不用手动导入。⚠️ 未真机验证；等长只对上述机型/系统成立，其他机型/系统原字体大小不同仍可能校验失败。Italic / Mono 已于 v1.3.2 换子集版解决。

#### v1.3.0 扩大字符适配（英语 + 拼音）

三款 × 三槽位共 9 个文件同名更新，`fonts.json` 条目不变，重新应用即可。

- **拼音全表**：大小写带声调元音 āáǎà ēéěè īíǐì ōóǒò ūúǔù ǖǘǚǜ、ü、ê、ńňǹḿ 全部补齐；组合附加符号（U+0300–U+036F，覆盖 100 个）零字宽左移定位，可任意组合声调。
- **英语/拉丁扩展**：Latin Extended-A/B 全覆盖、Latin Extended Additional 255 个、IPA 音标全覆盖、希腊 121、西里尔 250；智能引号、破折号、省略号等通用标点 81 个，货币 28 个，分数/圈号 53 个，上下标 42 个，箭头 31 个，数学符号 40 个，几何/杂项符号、勾叉星等常用符号一并补齐。
- **中文标点**：补 〇〘〙〚〛〰，常用中文标点齐全。
- 缺字形从各款配对拉丁字体补（文楷 Fira Sans、得意黑 Inter ExtraBold、思源 Inter，互为兜底），斜体槽真斜切、等宽槽等宽居中，UPM 2048 度量不变。

#### v1.2.0 全局覆盖（三槽位全补）

三款风格各补齐 Italic（真斜切字形）与 Mono（拉丁/数字等宽 0.6em、汉字全角）变体，共 9 个文件。覆盖范围：凡系统字体（SFUI）渲染的地方——设置、控制中心、通知、桌面图标标签、App 内系统字体、斜体与等宽文本——英文、数字、中文一起换。机制限制：锁屏大时钟不在三槽位内（v1.3.2 起提供时钟 ttc）；圆体（SF Rounded）、紧凑体（SF Compact）、衬线（New York）等设计变体 lara 未开放覆写；明确指定苹方的 App/网页、键盘、Emoji 不受影响（Emoji 覆写被 lara 主动禁用防崩溃）；生僻字不在 GB2312 子集内，仍回退苹方。

#### v1.1.1 修复英文/数字重叠

- 根因：三款字体 UPM 为 1000，而 SFUI 及官方 larafonts 移植字体为 2048；系统按 SFUI 度量取字时拉丁/数字 advance 被缩放约一半，字母数字互相重叠（汉字走苹方回退故正常）。
- 三款整体缩放至 UPM 2048，与 SFUI 一致；行高度量随之对齐（1950/-494）。
- 英文/数字/常用标点移植合并：霞鹜文楷配 Fira Sans、得意黑配 Inter ExtraBold、思源黑体配 Inter Regular，字形与字宽一并移植并按 cap 高对齐基线。

#### v1.1.0 优化（修复文字重叠/挤压）

- 按官方 larafonts 移植方法补齐 SFUI 可变字体身份表（fvar/avar/STAT/trak/meta + 空 gvar），系统按字重/光学尺寸取字时不再错位。
- 删除 GPOS/GSUB 半宽与字距挤压特性（halt/chws/palt/kern），避免中文标点和字距被压窄重叠。
- 得意黑字宽由 0.8em 归一化到全角 1.0em 并居中字形，清除误标的斜体标记（避免系统再合成斜切）。
- 三款行高度量对齐 SFUI 比例（ascent 952 / descent -241 @UPM1000），界面文字不跳行、不裁切。
