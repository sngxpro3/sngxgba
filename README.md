# SngxGBA

Scripting 内的 GBA 模拟器（无需 Pro、离线运行、不联网）。作者：少年歌行。

## 一键导入

[一键导入 SngxGBA](https://scripting.fun/import_scripts?urls=%5B%22https%3A%2F%2Fgithub.com%2Fsngxpro3%2Fsngxgba%2Freleases%2Flatest%2Fdownload%2FSngxGBA.scripting%22%5D)

或下载 Release 中的 `SngxGBA.scripting` 手动导入 Scripting。

## v1.2.4 推翻重做说明

旧版（v0.3.x）基于 gbajs2 纯 JS 核心，音频卡顿、混合音效丢失。本版推翻重做：

- **全新核心**：SkyEmu WASM 核心离线内嵌（逐像素 PPU，画面/音频完整复刻），单线程、无需 SharedArrayBuffer，适配 Scripting 无源 WebView。
- **内核汉化**：菜单与按键标签全部中文（见上游汉化内核仓库）。
- **金手指**：Action Replay 代码支持，外层金色「🔑 金手指」按钮打开粘贴注入面板，代码可直接粘贴注入。
- **内置游戏**：Minicraft for GBA（开源 homebrew）。
- **载入自己的游戏**：支持 .gba / .gb / .gbc / .zip，经外层按钮调起 iPhone 文件选择。
- **功能**：即时存档槽、倒带、快进、暂停、音量调节。
- **界面**：套 NES 项目式 UI 壳（标题 + 功能按钮 + 状态行）；隐藏核心自带「从文件中载入 ROM」行，手机上用外层按钮。
- **零 Pro、不联网**：全部功能本地离线实现。

## 上下游

- 上游汉化内核：https://github.com/sngxpro3/skyemu-zh （本项目内嵌的汉化版 SkyEmu.js/wasm 由其构建）
- 原项目 SkyEmu：https://github.com/skylersaleh/SkyEmu （MIT 许可证，见 LICENSE-SkyEmu.txt）

## 说明

- 不含任何商业 ROM；内置 Minicraft 为 GPL-3.0 开源 homebrew（Vulcalien/minicraft-gba）。
- 本仓库遵循 Scripting 社区自发布规范：根目录单脚本（script.json + index.tsx），topic `scripting-script`。
- 构建：`python3 build.py` 生成 game-html.ts（内嵌汉化核心与内置游戏）。
