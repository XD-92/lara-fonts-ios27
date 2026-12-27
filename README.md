# lara-fonts-ios27

给 lara / lara-f2 的 Font Overwrite 用的中文字体仓库，iOS 27 可用（lara-f2 在 iPhone 16 Pro + iOS 27.0.1 实测可跑）。

三个字体都已移植处理：子集化（GB2312 常用汉字 + 英文 + 标点，2–3.7MB）并改成 SFUI 内部名，覆写 `/System/Library/Fonts/Core/SFUI.ttf` 后英文和中文一起换。

- **霞鹜文楷 LXGW WenKai** — 楷体风
- **得意黑 Smiley Sans** — 粗斜黑体
- **思源黑体 Noto Sans SC** — 接近苹方的稳妥选择

![样张](specimen.png)

## 用法

1. 装 lara-f2（iOS 27）或 lara（iOS 17–18.7.1 / 26.0.x），跑完初始化。
2. Tweaks → Font Overwrite → 右上角盒子图标 → 添加仓库：
   `https://raw.githubusercontent.com/asac123/lara-fonts-ios27/main/fonts.json`
3. 点字体应用，再点 Respring。

也可以直接下载 `fonts/` 里的 .ttf，在 Font Overwrite 里 Import Font 导入。

## 注意

- 实验性：字体覆写靠 VFS，重启手机后恢复原字体，不会真改系统文件。
- 子集只含 GB2312 常用字，生僻字会回退苹方显示，不会缺字。
- 字体不兼容时界面文字可能乱掉，重启即可恢复。
- 中文是否全界面生效取决于系统字体回退，个别 App 可能仍显示苹方。

## 字体来源与许可

- 霞鹜文楷：https://github.com/lxgw/LxgwWenKai （SIL OFL 1.1）
- 得意黑：https://github.com/atelier-anchor/smiley-sans （SIL OFL 1.1）
- 思源黑体 / Noto Sans SC：https://github.com/google/fonts （SIL OFL 1.1）

移植方法：fontTools 子集化 + 替换 name 表为 SFUI（.SFUI-Regular）。
