---
name: godot-mcp
description: Godot MCP（Coding-Solo/godot-mcp，MIT）：AI 通过 MCP 启动 Godot 编辑器、运行项目、建场景、读调试输出。用户提到 Godot MCP、用 AI 做 Godot 游戏时使用。服务端已装并握手验证，宿主 Godot 需另装。
---
# Godot MCP

来源：https://github.com/Coding-Solo/godot-mcp（MIT，约6600星；社区项目，Godot 无官方 MCP）。免费，无需 API Key，本地 stdio。
维护提醒：最后提交 2026-04-16（修复任意脚本实例化 RCE，CVE-2026-25546 相关），npm 版 0.1.1 旧且缺该修复——必须用 GitHub 源码构建版，不要用 npx 的 npm 包。另有更新的社区替代 hi-godot/godot-ai（MIT，需 Godot 4.7+），用户要换再评估。

## 本机状态（2026-12-29 审查安装）
- 源码：`<本地插件目录>`（commit 1209744，含 RCE 修复）
- 服务端已构建：`node <本地插件目录>`（Node≥18），MCP 握手+tools/list 验证通过（launch_editor/run_project/create_scene 等14工具）。
- 缺宿主：本机 VM 无 Godot；实际运行需 Godot 4.x 可执行文件，路径用环境变量 `GODOT_PATH` 指定（Mac 常见 `/Applications/Godot.app`）。

## 用户 Mac 上启用
1. 装 Godot 4.x（Mac 支持，免费）。
2. MCP 客户端配置 command=node，args 指向 build/index.js 绝对路径，env 设 GODOT_PATH。
3. 不要照抄 Cline 示例的 autoApprove 全开（run_project 和场景写入都在内）。

## 安全
- 能启动编辑器、运行项目、写场景文件，等同本地执行；只对自己项目开，不自动批准全部工具。
- 游戏线已停：非用户再开口不顺手做游戏。
