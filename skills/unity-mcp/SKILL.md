---
name: unity-mcp
description: Unity MCP（CoplayDev/unity-mcp，MIT）：AI 通过 MCP 操控 Unity Editor 搭场景、改脚本、管资产。用户提到 Unity MCP、用 AI 做 Unity 游戏、Unity 插件时使用。服务端已装在本机，宿主 Unity Editor 需用户 Mac 上另装。
---
# Unity MCP · MCP for Unity

来源：https://github.com/CoplayDev/unity-mcp（MIT，约1.7万星，2026-12-28 仍活跃，v10.4.x；非 Unity 官方，Aura 赞助维护）。免费，无需 API Key，本地运行、默认无遥测。

## 本机状态（2026-12-29 审查安装）
- 源码：`<本地插件目录>`（commit e6f6d2e）
- 服务端已装：`<本地插件目录>`，stdio MCP 握手验证通过（需 `NO_PROXY=localhost,127.0.0.1`，本机代理环境变量会干扰 httpx）。
- 缺宿主：本机 VM 无 Unity Editor，工具实际操控需 Unity 实例连上后才可用。

## 用户 Mac 上启用（需他本人装 Unity）
1. 装 Unity 2021.3 LTS–6.x（Mac 支持）。
2. Unity 项目 Package Manager 加 git URL：`https://github.com/CoplayDev/unity-mcp.git?path=/MCPForUnity#main`（建议 pin 版本 tag）。
3. Unity 内 Window → MCP for Unity → Configure All Detected Clients，自动配 MCP 客户端；服务端需 Python 3.10+（uv 管理）。

## 安全
- 服务端默认绑 127.0.0.1，不要改成公网监听；它能改脚本/跑测试/构建，等同本地代码执行权限，只在自己项目里开。
- 游戏线已停：非用户再开口不顺手做游戏，只装插件/答用法。
