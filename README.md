<div align="center">

# SngxGBA

**基于 iOS 平台 Scripting 的 GBA 模拟器项目 · 无需 Pro 功能**

在 iPhone 的 Scripting 里离线畅玩 GBA / GB / GBC · 内核全中文 · 金手指粘贴注入 · 不联网

[![Version](https://img.shields.io/github/v/release/sngxpro3/sngxgba?style=for-the-badge&color=7c3aed)](https://github.com/sngxpro3/sngxgba/releases)
[![Platform](https://img.shields.io/badge/iOS-Scripting-black?style=for-the-badge&logo=apple)](https://github.com/sngxpro3/sngxgba)
[![Pro](https://img.shields.io/badge/Scripting_Pro-无需-brightgreen?style=for-the-badge)](https://github.com/sngxpro3/sngxgba)
[![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)](https://github.com/sngxpro3/sngxgba)
[![Stars](https://img.shields.io/github/stars/sngxpro3/sngxgba?style=for-the-badge&color=f59e0b)](https://github.com/sngxpro3/sngxgba/stargazers)

当前版本 **v1.2.4** · 作者 **少年歌行**

> 📢 **欢迎加入少年歌行 Telegram 频道：[@sngxpost](https://t.me/sngxpost)**
> 频道持续更新 iOS 开源项目、IPA 分享、工具资讯与教程，SngxGBA 新版本第一时间发布。

</div>

---

> 🎮 **SngxGBA 是运行在 iOS 平台 Scripting 内的 GBA 模拟器脚本，全部功能基于 Scripting 免费能力实现，无需 Pro 功能、无需联网。**
> 核心为 SkyEmu WASM 离线内嵌，菜单与按键标签内核汉化，打开即玩。

## 📑 目录

- [✨ 功能](#-功能)
- [📥 安装](#-安装)
- [🚀 用法](#-用法)
- [🔑 金手指教程](#-金手指教程)
- [📝 更新日志](#-更新日志)
- [🙏 致谢与上游参考](#-致谢与上游参考)
- [⚠️ 免责声明](#️-免责声明)
- [开源协议](#开源协议)

---

## ✨ 功能

> 📦 **现代 WASM 核心 + 内核汉化**
> 画面/音频完整复刻 · 菜单按键全中文 · 离线运行

| | 功能 | 一句话 |
|---|---|---|
| 🕹️ | **SkyEmu 核心** | WASM 离线内嵌，逐像素 PPU，画面与音频完整复刻 |
| 🇨🇳 | **内核汉化** | 菜单、设置、按键标签全部中文（上游 [skyemu-zh](https://github.com/sngxpro3/skyemu-zh) 构建） |
| 🔑 | **金手指** | Action Replay 代码支持，外层面板粘贴注入，不用逐字敲 |
| 🎮 | **内置游戏** | Minicraft for GBA（开源 homebrew），装好就能玩 |
| 📂 | **载入自己的游戏** | `.gba` / `.gb` / `.gbc` / `.zip`，按钮调起 iPhone 文件选择 |
| 💾 | **即时存档** | 多存档槽，随时保存/恢复 |
| ⏪ | **倒带 / 快进** | 倒带回溯、快进刷级、暂停、音量调节 |
| 📱 | **触屏手柄** | 十字键 + A/B + L/R + START/SELECT，中文标签 |
| 🔌 | **离线运行** | 核心与游戏全内嵌，不联网、无需 Pro |

---

## 📥 安装

### 方式一：一键导入（推荐）

在 iPhone 上点开下面链接，自动跳入 Scripting 导入：

### 👉 [一键导入 SngxGBA](https://scripting.fun/import_scripts?urls=%5B%22https%3A%2F%2Fgithub.com%2Fsngxpro3%2Fsngxgba%2Freleases%2Flatest%2Fdownload%2FSngxGBA.scripting%22%5D)

### 方式二：手动导入

1. 到 [Releases](https://github.com/sngxpro3/sngxgba/releases) 下载最新 `SngxGBA.scripting`。
2. 在 Scripting 中导入该文件。
3. 运行脚本即可，**不需要开通 Scripting Pro**。

> 本仓库遵循 Scripting 社区自发布规范：公开仓库、根目录单脚本（`script.json` + `index.tsx`）、topic `scripting-script`，官方扫描器定期收录进 Script Library。

---

## 🚀 用法

1. **玩内置游戏**：打开脚本，点「Minicraft（内置）」即可开玩。
2. **载入自己的游戏**：点「载入自己的游戏」，在 iPhone 文件选择里挑 `.gba` / `.gb` / `.gbc` / `.zip` 文件。
3. **打开菜单**：点画面左上角菜单键，存档、设置、按键、金手指都在里面（全中文）。
4. **存档/倒带/快进**：菜单「存档」区多槽位保存恢复；顶部工具栏可倒带、暂停、快进、调音量。

---

## 🔑 金手指教程

1. 先在菜单「Action Replay 代码」区点「＋新建」，打开代码输入框。
2. 点脚本顶部金色「🔑 金手指」按钮，打开粘贴面板。
3. 把代码粘贴进大文本框（一行一条，格式 `XXXXXXXX YYYYYYYY`）。
4. 点「注入到游戏」，代码自动逐字填入输入框。
5. 回到菜单点 ✓ 启用，勾选即生效。

---

## 📝 更新日志

> 维护约定：每个版本发布时在此逐项详细记录新增功能与优化，新版本条目加在最上方，历史条目不删改。

### v1.2.4（推翻重做）

- 🔥 **推翻重做**：旧版（v0.3.x）基于 gbajs2 纯 JS 核心，音频卡顿、混合音效丢失；本版整体推翻，换用现代轮子重构
- 🕹️ **全新核心**：SkyEmu WASM 核心离线内嵌（逐像素 PPU，画面/音频完整复刻），单线程、无需 SharedArrayBuffer，适配 Scripting 无源 WebView
- 🇨🇳 **内核汉化**：启用上游中文翻译表并补齐缺失条目、内嵌 Noto CJK 子集字体、默认中文，菜单与按键标签全部中文；汉化成果开源在上游仓库 [sngxpro3/skyemu-zh](https://github.com/sngxpro3/skyemu-zh)
- 🔑 **金手指**：Action Replay 代码支持，顶部金色「🔑 金手指」按钮打开粘贴注入面板，代码可直接粘贴注入
- 🎮 **内置游戏**：Minicraft for GBA（开源 homebrew）
- 📂 **载入自己的游戏**：支持 `.gba` / `.gb` / `.gbc` / `.zip`，外层按钮调起 iPhone 文件选择；隐藏核心自带「从文件中载入 ROM」行，手机上用外层按钮
- 💾 **完整功能**：即时存档槽、倒带、快进、暂停、音量调节
- 📱 **界面**：NES 项目式 UI 壳（标题 + 功能按钮 + 状态行）
- 🔌 **零 Pro、不联网**：全部功能基于 iOS Scripting 免费能力本地离线实现

<details>
<summary>📜 历史版本日志（v0.3.x 及更早，点击展开）</summary>

### v0.3.5

- 🔊 gbajs2 纯 JS 核心版最终版：音频解锁修复，真机声音正常
- 🎮 内置 Minicraft，支持载入自己的 `.gba` / `.zip`

### v0.3.0

- 🔄 核心由 GBA.js 换为社区维护的 gbajs2

### v0.2.0

- 🕹️ 首个纯 JS 核心版（GBA.js）

</details>

---

## 🙏 致谢与上游参考

| 项目 | 说明 |
|---|---|
| [skylersaleh/SkyEmu](https://github.com/skylersaleh/SkyEmu) | 模拟器核心原项目（MIT 许可证，见 `LICENSE-SkyEmu.txt`） |
| [sngxpro3/skyemu-zh](https://github.com/sngxpro3/skyemu-zh) | 本项目上游：SkyEmu 内核汉化版（菜单/按键中文、CJK 字体、隐藏文件载入行），开源供其他人使用 |
| [Vulcalien/minicraft-gba](https://github.com/Vulcalien/minicraft-gba) | 内置游戏 Minicraft for GBA（GPL-3.0 开源 homebrew） |
| Scripting | iOS 平台脚本运行环境，本项目全部功能基于其免费能力实现，无需 Pro |

---

## ⚠️ 免责声明

- 本项目**不含任何商业 ROM**，内置游戏为开源 homebrew；请使用你自己合法拥有的游戏文件。
- 本项目为开源学习与交流用途，与任天堂、SkyEmu 原作者无隶属关系。
- 使用金手指、存档等功能造成的游戏数据异常请自行备份。

---

## 开源协议

- 本仓库脚本代码：MIT 许可证（见 `LICENSE`）
- SkyEmu 核心：MIT 许可证（见 `LICENSE-SkyEmu.txt`），汉化构建见上游 [skyemu-zh](https://github.com/sngxpro3/skyemu-zh)
- 内置 Minicraft：GPL-3.0

构建方式：`python3 build.py` 生成 `game-html.ts`（内嵌汉化核心与内置游戏）。
