# lara-fonts-ios27

> **⚠️ 仅在 iPhone 16 Pro / iOS 27.0.1 上试验过。** 其他机型、其他系统版本未验证；实验性功能，重启手机后恢复原字体。Only tested on iPhone 16 Pro + iOS 27.0.1; other devices/versions unverified. Experimental — reboot restores the original font.

给 lara / lara-f2 的 Font Overwrite 用的中文字体仓库。

三个字体都已移植处理：子集化（GB2312 常用汉字 + 英文 + 标点）并改成 SFUI 内部名，覆写 `/System/Library/Fonts/Core/SFUI.ttf` 后英文和中文一起换。

- **霞鹜文楷 LXGW WenKai** — 楷体风，阅读感好
- **得意黑 Smiley Sans** — 粗斜黑体，标题感强
- **思源黑体 Noto Sans SC** — 接近苹方的稳妥选择

![样张](specimen.png)

## 用法

1. 装 lara-f2（iOS 27）或 lara（iOS 17–18.7.1 / 26.0.x），跑完初始化。
2. Tweaks → Font Overwrite → 右上角盒子图标 → 添加仓库：
   `https://raw.githubusercontent.com/asac123/lara-fonts-ios27/main/fonts.json`
3. 点字体应用，再点 Respring。

也可以直接下载 `fonts/` 里的 .ttf，在 Font Overwrite 里 Import Font 导入。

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
- 拉丁/数字字形：Fira Sans（https://github.com/mozilla/Fira，SIL OFL 1.1）、Inter（https://github.com/rsms/inter，SIL OFL 1.1）

许可全文见 [OFL.txt](OFL.txt)。移植方法：fontTools 子集化 + 替换 name 表为 SFUI（.SFUI-Regular）+ 嫁接 SFUI 可变轴表。
