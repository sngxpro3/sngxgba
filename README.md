# SngxGBA · GBA 模拟器

在 [Scripting](https://scripting.fun) 里运行的 Game Boy Advance 模拟器，**不需要 Pro 功能**。
虚拟手柄（方向键 + A/B + L/R 肩键 + START/SELECT）、声音齐全，
内置开源自制游戏《Minicraft for GBA》，也可以载入你自己的 `.gba` / `.zip` 游戏文件游玩。

## 一键导入

[点此导入 Scripting](https://scripting.fun/import_scripts?urls=[https://github.com/sngxpro3/sngxgba/releases/latest/download/SngxGBA.scripting])

也可以在 [Releases](https://github.com/sngxpro3/sngxgba/releases) 下载 `SngxGBA.scripting` 后手动导入。

## 使用教程

### 1. 打开就玩（内置游戏）
导入后打开脚本，内置的《Minicraft for GBA》（Vulcalien 的开源自制游戏）会自动运行。
- 左下：方向键；右下：A / B 键
- 画面上方两侧：L / R 肩键
- 下方中间：SELECT / START / 复位
- 声音在第一次点按任意按键后开启（iOS 音频策略要求）；被电话等打断后会自动恢复

### 2. 载入自己的游戏
点「载入自己的游戏」，从「文件」App 里选你的 `.gba` 文件，或装着 `.gba` 的 `.zip` 压缩包，
选中后立即切换运行。游戏文件只在本机运行，不上传。

### 3. 键盘（外接键盘时）
方向键移动，`Z` = A，`X` = B，`A` = L，`S` = R，`Enter` = START，`\` = SELECT。

## 说明与限制
- 本仓库**不包含任何商业游戏 ROM**；内置游戏为 GPL-3.0 开源自制游戏，请只载入你有权使用的游戏文件。
- 核心为纯 JS 实现，兼容性与帧率不及桌面模拟器；个别游戏可能画面/声音异常。
- 只支持 GBA 游戏，不支持 GB / GBC 卡带。
- 电池存档与即时存档暂未持久化，关闭脚本后进度不保留（后续版本补）。

## 实现原理
- 原生壳 `index.tsx` 只有几十行：把 `game-html.ts` 里的单文件 HTML 用 WebView 全屏呈现，
  关闭时把页面存档数据拉回 Scripting Storage。
- 模拟器核心是 [gbajs2](https://github.com/andychase/gbajs2)（andychase 社区维护的 GBA.js 分支，
  BSD-2-Clause，纯 JavaScript）：`core2/js/` 按官方 `index.html` 顺序拼接为单文件，
  `build.py` 把核心、BIOS stub 与内置 ROM 全部内联成一个 HTML，零网络请求。
- 为什么不用 mGBA WASM：该构建依赖共享内存与线程（SharedArrayBuffer），
  Scripting 的无源 WebView 没有跨源隔离，无法启动；纯 JS 核心是正路。
- iOS 音频要点：AudioContext 初始为 `interrupted`/`suspended`，必须在用户手势里
  `resume()` 并重新连接输出节点；被来电打断后同样处理（状态不是 `running` 就恢复）。

## 构建
```bash
python3 build.py   # 重新生成 game-html.ts
```
打包 `.scripting` 时排除 `core/`、`core2/`、`mgba.*`、`minicraft.gba`（已内联进 HTML）。

## 致谢与许可证
- gbajs2 © Andrew Chase / GBA.js © Jeffrey Pfau，BSD-2-Clause
- Minicraft for GBA © Vulcalien，GPL-3.0
- 本脚本（壳与界面）MIT，作者：少年歌行
