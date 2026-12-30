---
name: blender-mcp
description: Blender MCP / MCP for Blender（ahujasid/mcp-for-blender，GPL-3.0-or-later）：AI 通过 MCP 操控 Blender 建模、搭场景、材质灯光、低多边形导出。用户提到 Blender MCP、AI 建模、做游戏模型时使用。服务端已装并握手验证，宿主 Blender 需另装。
---
# Blender MCP · MCP for Blender

来源：https://github.com/ahujasid/mcp-for-blender（原 blender-mcp，约4.2万星，2026-12-21 仍活跃；社区项目，非 Blender Foundation 官方）。许可证：v2.4.0 起 GPL-3.0-or-later（≤2.3.4 为 MIT）。核心本地免费、无需 Key；可选 Premium（约$10/月起）及 Tripo/Meshy 等生成服务需自备 Key 或付费——未开通、不要填 Key。

## 本机状态（2026-12-29 审查安装）
- 源码：`<本地插件目录>`（commit ed60f22）
- 服务端已装：`<本地插件目录>`，MCP 握手验证通过。
- 缺宿主：本机 VM 无 Blender；需 Blender 3.0+ 里装 addon.py 插件并启动 socket 服务，AI 才能操控场景。

## 用户 Mac 上启用
1. 装 Blender 3.0+（Mac 支持，免费）。
2. Blender 偏好设置→插件→安装源码里的 `addon.py` 并启用，在侧栏启动 MCP 服务（默认本地端口）。
3. MCP 客户端 command 指向 mcp-for-blender 可执行文件（或 uvx mcp-for-blender，需 uv）。

## 安全
- execute_blender_code 在 Blender 里跑任意 Python，等同本地代码执行；addon socket 无鉴权，只在本机开、不用时关。
- 导入的资产（Poly Haven/Sketchfab 等）逐个核许可证再商用。
- 游戏线已停：非用户再开口不顺手做游戏/模型。
