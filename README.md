# lara-fonts-ios27

> **⚠️ 仅在 iPhone 16 Pro / iOS 27.0.1 上试验过。** 其他机型、其他系统版本未验证；实验性功能，重启手机后恢复原字体。Only tested on iPhone 16 Pro + iOS 27.0.1; other devices/versions unverified. Experimental — reboot restores the original font.

给 lara / lara-f2 的 Font Overwrite 用的中文字体仓库：**霞鹜文楷 LXGW WenKai**（楷体风）、**得意黑 Smiley Sans**（粗斜黑体）、**思源黑体 Noto Sans SC**（接近苹方）。字体经子集化（GB2312 常用汉字 + 英文 + 标点）并改成 SFUI 内部名，英文和中文一起换。

![样张](specimen.png)

## v1.4.0 全局替换（标准 / 斜体 / 等宽 + 苹方 + 时钟候选）

- **思源 / 文楷完整全局包**：每款 10 个文件 = ①Standard + ②Italic + ③Mono + 苹方 PingFangUI + 锁屏时钟 6 个候选。
- **得意黑**：本版提供 ①Standard + ②Italic + ③Mono 三槽位文件（暂无苹方 / 时钟包）。
- **英文重叠修复**：修复拉丁 / 英文字母与数字重叠问题，三款重新应用即可。
- **实验性重启恢复**：全部靠 VFS 覆写，不真改系统文件；重启手机即恢复原字体，重启后需重新应用整套。
- Release 附件包含 `fonts/` 全部 23 个文件，也可直接在仓库 `fonts/` 目录下载。

### 详细教程

**0. 准备**

1. 装 lara-f2（iOS 27）或 lara（iOS 17–18.7.1 / 26.0.x），先 Initialize System 成功（别先开 Cyanide，漏洞状态会互相污染）。
2. 选定一款风格，中途不要混用不同风格的文件；全部步骤做完再 Respring。

**1. 加源（标准 / 斜体 / 等宽选槽）**

Tweaks → Font Overwrite → 右上角盒子图标 → 添加仓库（源链接）：

```
https://raw.githubusercontent.com/asac123/lara-fonts-ios27/main/fonts.json
```

源里每款有 3 条：①Standard、②Italic子集、③Mono子集。

| 步骤 | 文件（以文楷为例，思源/得意黑同理换前缀） | 操作 |
|---|---|---|
| ① Standard | `LXGWWenKai-SFUI.ttf` | 仓库列表点「（全局①Standard）」应用（仓库条目只能打 Standard 槽） |
| ② Italic | `LXGWWenKai-SFUIItalic.ttf` | 下载后 Import Font 导入，顶部槽位选 **Italic** 再应用。⚠️ 不要在仓库列表直接点②条目，会打进 Standard 槽 |
| ③ Mono | `LXGWWenKai-SFUIMono.ttf` | 下载后 Import Font 导入，顶部槽位选 **Mono** 再应用。同样不要在仓库列表直接点③ |

思源前缀 `NotoSansSC-`、得意黑前缀 `SmileySans-`，后缀相同。②③为拉丁+拼音+符号子集（目标文件小，全量塞不进），中文斜体/等宽回退①Standard。

**2. Custom Overwrite 路径表（苹方 + 时钟 6 候选）**

先把要用的文件下载存到「文件」App，再到 Tweaks → System → **Custom Overwrite**：目标填下表路径，源选对应文件，点 Overwrite，看到 `overwrite ok` 再做下一个。文楷用 `LXGW` / `LXGWClock-` 前缀，思源用 `Noto` / `NotoClock-` 前缀。

| # | 用途 | 源文件（文楷 / 思源） | 目标路径 |
|---|---|---|---|
| ④ | 苹方 | `LXGW-PingFangUI.ttc` / `Noto-PingFangUI.ttc` | `/System/Library/Fonts/LanguageSupport/PingFangUI.ttc` |
| ⑤ | 时钟候选 1 | `LXGWClock-SFUISoft.ttc` / `NotoClock-SFUISoft.ttc` | `/System/Library/Fonts/CoreUI/SFUISoft.ttc` |
| ⑥ | 时钟候选 2 | `LXGWClock-ADTNumeric.ttc` / `NotoClock-ADTNumeric.ttc` | `/System/Library/Fonts/Core/ADTNumeric.ttc` |
| ⑦ | 时钟候选 3 | `LXGWClock-LockClock.ttf` / `NotoClock-LockClock.ttf` | `/System/Library/Fonts/AppFonts/LockClock.ttf` |
| ⑧ | 时钟候选 4 | `LXGWClock-SFCompact.ttf` / `NotoClock-SFCompact.ttf` | `/System/Library/Fonts/Core/SFCompact.ttf` |
| ⑨ | 时钟候选 5 | `LXGWClock-SFCompactRounded.ttf` / `NotoClock-SFCompactRounded.ttf` | `/System/Library/Fonts/Core/SFCompactRounded.ttf` |
| ⑩ | 时钟候选 6 | `LXGWClock-SFUIRounded.ttf` / `NotoClock-SFUIRounded.ttf` | `/System/Library/Fonts/Core/SFUIRounded.ttf` |

即完整替换共 **10 个文件**：①②③走 Font Overwrite 选槽，④–⑩走 Custom Overwrite 逐个覆写。时钟文件只含数字 0-9、冒号、点、空格，name 表为推测原名，属于候选实验：某个报失败就跳过记下，不要因此重启；猜错只会时钟不变。

**3. Respring**

10 个文件全部做完后 Respring，检查：设置/通知/桌面标签等全局文字、斜体与等宽文本、明确指定苹方的界面、锁屏大时钟。时钟没变别重启（重启会还原已生效的全局字体），可在同一会话核对路径与源文件后再试。

**4. 重启恢复（实验性）**

重启手机，全部覆写还原为原字体，不会真改系统文件；重启后想再换，需从第 0 步重新应用整套。界面文字乱掉时同样重启恢复。

**5. 注意事项**

- 仅 iPhone 16 Pro / iOS 27.0.1 试验过；Standard 等长填充只对该机型/系统原 `SFUI.ttf` 大小成立，其他机型/系统可能校验失败。
- 子集只含 GB2312 常用字，生僻字回退苹方，不缺字。
- 圆体/紧凑体/衬线等设计变体、键盘、Emoji 不在三槽位内，个别界面仍是原样；时钟为候选实验，未真机验证完整流程。
- 中文是否全界面生效取决于系统字体回退，个别 App 可能仍显示苹方。

## 历史版本

### v1.3.2 全局补齐（Italic/Mono 子集 + 锁屏时钟）

实测目标文件 `SFUIItalic.ttf` 约 1.1MB、`SFUIMono.ttf` 约 219KB，全量字体塞不进；三款②③换子集版（Italic 约 310KB、Mono 约 172KB，不含中文）。时钟 ttc 走 Custom Overwrite 实验性覆写。

### v1.3.1 Standard 等长填充

三款 Standard 尾部补零到与 iPhone 16 Pro / iOS 27.0.1 系统 `SFUI.ttf` 等长（7,872,452 字节），修 lara-f2 读回校验失败。

### v1.3.0 扩大字符适配

拼音全表、Latin Extended、IPA、希腊、西里尔、标点/货币/箭头/数学符号补齐；汉字仍 GB2312 6763 字，生僻字回退苹方。

### v1.2.0 全局覆盖 / v1.1.x 重叠修复

三款各补齐 Italic（真斜切）与 Mono（拉丁/数字等宽）变体；UPM 对齐 SFUI 的 2048、嫁接可变轴表、删除字距挤压特性，修复英文/数字重叠与挤压。

## 字体来源与许可

- 霞鹜文楷：https://github.com/lxgw/LxgwWenKai （SIL OFL 1.1）
- 得意黑：https://github.com/atelier-anchor/smiley-sans （SIL OFL 1.1）
- 思源黑体 / Noto Sans SC：https://github.com/google/fonts （SIL OFL 1.1）
- 拉丁/数字字形：Fira Sans（https://github.com/mozilla/Fira，SIL OFL 1.1）、Inter（https://github.com/rsms/inter，SIL OFL 1.1）

许可全文见 [OFL.txt](OFL.txt)。移植方法：fontTools 子集化 + 替换 name 表为 SFUI（.SFUI-Regular）+ 嫁接 SFUI 可变轴表。
