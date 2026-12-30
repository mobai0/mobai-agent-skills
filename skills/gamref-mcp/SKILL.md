---
name: gamref-mcp
description: GamRef MCP：游戏 UI 参考库远程 MCP（10万+已上线游戏界面+工程规格）。用户提到 GamRef、游戏 UI 参考、美化游戏 UI 时使用。付费 Pro 服务，未开通未安装。
---
# GamRef MCP（未安装：付费）

核实（2026-12-29）：真实存在，官网 https://gamref.com/mcp ，远程 MCP 地址 https://gamref.com/api/mcp ，已上架 Claude 连接器目录（com.gamref/gamref，2026-12-07 上架）。功能：查已上线游戏界面、UI 模式规格（design tokens/层级/9-slice/状态机）、生成 UI 素材，9 个工具（find_patterns/get_pattern_summary/get_screen_spec 等）。

## 为什么没装
- 远程 MCP 是 **Pro 付费功能**（官网明示 Upgrade to a paid plan，限额 60/分钟、1500/天），需注册账号+OAuth 登录+付费。按用户规矩付费服务未经确认不注册不付费，故未安装、未填任何凭据。
- 网站免费版可浏览参考图，不接 MCP 也能看。

## 若用户决定开通
1. gamref.com 注册并升级 Pro（价格以官网为准，审查时未核到具体月费）。
2. MCP 客户端加远程地址 https://gamref.com/api/mcp，浏览器 OAuth 登录（无需 API Key）。
3. 按官网建议把「做游戏 UI 前先查 GamRef」写入项目 AGENTS.md/CLAUDE.md 规则。
- 游戏线已停：开通与否等用户拍板，不顺手做游戏。
