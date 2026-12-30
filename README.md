# Mobai Agent Skills

**46 个从真实日常使用里磨出来的 AI 智能体技能：让你的智能体少犯重复错误、交付前自查、没验证就明说。**

每个技能是一个目录，核心是 `SKILL.md`，写清触发条件、流程、边界和验收方法。不是堆提示词，而是把「被纠正过的坑」写成下次自动执行的规矩：附件先核实、数字先算再报、第三方技能先审安全再装、交付带证据。

## 快速安装

```bash
git clone https://github.com/mobai0/mobai-agent-skills.git
# 挑需要的技能目录，复制到你的智能体技能目录
cp -r mobai-agent-skills/skills/x-reader ~/.claude/skills/
# Muse / Codex 等支持 SKILL.md 的工具同理，复制到各自技能目录
```

- 多数技能是纯方法论文档，零依赖，复制即用。
- 带 `scripts/` 的技能（如 x-reader）为 Python 标准库实现，不需要额外安装包。
- 标了 MCP 的技能需要你自己装好对应宿主软件（如 Unity / Godot / Blender 本体），技能里写了接入步骤。

## 适用人群

- 每天用 Muse、Codex、Muse 等智能体干活，想让它更靠谱、少返工的人；
- 在智能体里跑求职筛选、邮件派活、排班、数据整理等真实事务的人；
- 做 AI 生图、视频、网页游戏，需要验收和成本护栏的人；
- 想给智能体装第三方技能、但怕踩安全坑的人。

## 技能清单（46 个）

### 智能体协作与可靠性（22）

| 技能 | 一句话 |
|---|---|
| [`attachment_grounding`](skills/attachment_grounding/) | 先数清附件真的附了几张图/视频，复述确认后再分析，不凭空补画面 |
| [`automation_delivery`](skills/automation_delivery/) | 自动化逐个数据源核实真接通，不拿一个源的接通冒充全部 |
| [`context-engineering`](skills/context-engineering/) | 上下文分层、硬约束原样保留、交接契约与唯一 id 防重复 |
| [`deadline_count_check`](skills/deadline_count_check/) | 到期日、剩余天数、次数、金额先算清口径再报，不目测 |
| [`email-sweep-complete-coverage`](skills/email-sweep-complete-coverage/) | 已读未读全邮箱扫，覆盖范围如实写进报告 |
| [`email_task_dispatch`](skills/email_task_dispatch/) | 邮件派活前逐项核实邮箱与自动执行能力，端到端测通再承诺 |
| [`external-model-crosscheck`](skills/external-model-crosscheck/) | 请其他模型当独立审计员，同材料盲审后对齐分歧出合并结论 |
| [`external_package_review`](skills/external_package_review/) | 审查外部代码包的算法、安全与体验，并打包交接给下一个审查者 |
| [`muse-operations`](skills/muse-operations/) | 智能体长期运维纪律：交付自检、排程设计、外部内容隔离、旧规则退役 |
| [`proactive_no_repeat_ask`](skills/proactive_no_repeat_ask/) | 主动消息发前先查当天发过什么，同一个选择不换说法重复问 |
| [`scheduling_calendar_destination`](skills/scheduling_calendar_destination/) | 日程先确认落哪个日历、节次换算成钟点，写完读回核对 |
| [`skill-evaluation-security-reliability`](skills/skill-evaluation-security-reliability/) | 第三方技能装前安全/可靠性/适配审计，只分析不安装 |
| [`third-party-tool-claim-audit`](skills/third-party-tool-claim-audit/) | 爆款工具先核代码再信宣传，逐个给结论和证据 |
| [`visual_build_acceptance`](skills/visual_build_acceptance/) | 游戏/页面/空间按用户真实入口截图实测验收，不让用户当质检员 |
| [`web_share_delivery`](skills/web_share_delivery/) | 分清本地构建、预览卡片、公开链接三层状态，逐层验证 |
| [`security-audit`](skills/security-audit/) | 装开源技能/仓库前的轻量安全审查清单 |
| [`find-skills`](skills/find-skills/) | 缺方法先查本地，再去 GitHub 找技能，核来源许可安全后确认安装 |
| [`darwin`](skills/darwin/) | 让已有技能持续进化：评估→改进→测试→保留或回滚 |
| [`memory-curator`](skills/memory-curator/) | 记忆定期提炼去重防膨胀，未经确认不纳入 |
| [`caveman`](skills/caveman/) | 极简回复模式，省额度、说人话 |
| [`grill-me`](skills/grill-me/) | 动手前先盘问需求，问清再执行，少做错方向 |
| [`karpathy-guidelines`](skills/karpathy-guidelines/) | 先思考、简单优先、外科手术式改动、目标驱动验证四条硬规矩 |

### 工作与生活（8）

| 技能 | 一句话 |
|---|---|
| [`job_application_screening`](skills/job_application_screening/) | 读 JD 职责原文筛掉中介外包与硬门槛不过的岗位，附评分与首聊草稿 |
| [`meeting_dictation_intake`](skills/meeting_dictation_intake/) | 口述会议时安静听完、按人分开收全，再整理成纪要 |
| [`staff_roster_scheduling`](skills/staff_roster_scheduling/) | 月度排班先分清硬约束与可谈项，按上月结尾衔接 |
| [`data-analysis`](skills/data-analysis/) | 先定义问题与口径再清洗对比，报数字带来源与时间 |
| [`shopping-coupon-eligibility`](skills/shopping-coupon-eligibility/) | 优惠券先核适用范围再算价，不拿未验证的券凑低价 |
| [`gaoqingshang`](skills/gaoqingshang/) | 高情商对话：先接情绪再谈事情，复述确认、给台阶，不用操控套路 |
| [`nuwa`](skills/nuwa/) | 把一个人的思维方式蒸馏成可调用的视角技能 |
| [`last30days`](skills/last30days/) | 研究任意主题最近 30 天的真实讨论，综合成带出处的简报 |

### 图像、视频与游戏（14）

| 技能 | 一句话 |
|---|---|
| [`batch_image_gallery`](skills/batch_image_gallery/) | 分批生图逐张查肢体关节比例，收藏删除持久化，拦截如实报 |
| [`imagegen`](skills/imagegen/) | 图像生成与视频交付工作流，含手机兼容格式与验收标准 |
| [`paid-generation-credit-guardrails`](skills/paid-generation-credit-guardrails/) | 付费生成额度护栏：生成前报成本、一次一批准、不静默重试 |
| [`asset-license-audit`](skills/asset-license-audit/) | 每个项目一份资产台账，许可证与署名逐项核 |
| [`badminton-physics`](skills/badminton-physics/) | 羽毛球飞行与击球的物理参数速查与校验流程 |
| [`game-acceptance`](skills/game-acceptance/) | 游戏验收门：先读规格，再按清单实测交付 |
| [`phaser-core`](skills/phaser-core/) | Phaser 3 网页游戏开发核心：选型、触控、性能与纹理图集 |
| [`playwright-interactive`](skills/playwright-interactive/) | 交互式浏览器测试：先查现有环境，不重复装 |
| [`scale-zoom-shot`](skills/scale-zoom-shot/) | Powers of Ten 尺度缩放长镜头：对数缩放跨数量级钻入拉出 |
| [`blender-mcp`](skills/blender-mcp/) | 用 MCP 操控 Blender 建模搭场景（宿主 Blender 需另装） |
| [`godot-mcp`](skills/godot-mcp/) | 用 MCP 启动 Godot、建场景、读调试输出（宿主需另装） |
| [`unity-mcp`](skills/unity-mcp/) | 用 MCP 操控 Unity Editor 搭场景改脚本（宿主需另装） |
| [`gamref-mcp`](skills/gamref-mcp/) | 游戏 UI 参考库 MCP 的接入说明（付费服务，未开通） |
| [`free-music`](skills/free-music/) | 按歌名/心情找免费音乐资源，只用官方源 |

### 工具与文化（2）

| 技能 | 一句话 |
|---|---|
| [`x-reader`](skills/x-reader/) | 免登录只读 X 帖子、回复与账号时间线，零依赖脚本 |
| [`zhuyou`](skills/zhuyou/) | 祝由十三科框架与民间小法整理，逐条标注来源、未验证明示 |

## 设计原则

- 先核实再动手：附件、数据源、许可证、到期日都先查证，不凭印象。
- 交付带证据：截图、实测、回放日志；没验证就明说未验证。
- 边界写死：哪些能自动做、哪些必须用户确认，技能里写清。
- 不拿替代品冒充：做不到就说卡在哪。

## 许可证与来源

本仓库自写内容以 MIT 许可证发布（见 LICENSE）。少数技能的方法论适配自公开开源项目，已在各自 `SKILL.md` 内注明来源（如 caveman、security-audit、nuwa、darwin、find-skills、grill-me、karpathy-guidelines、last30days、memory-curator、muse-operations），其原项目权利归原作者。第三方引擎/原文类技能（Anthropic 文档技能、HyperFrames、Apple HIG、AGPL 占星引擎等）未收录进本仓库，请到原项目获取。

## 免责声明

技能为个人实践整理，使用前请结合自己的工具与场景审查；涉及健康、财务、求职的技能不构成专业建议。
