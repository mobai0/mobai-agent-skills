# Mobai Agent Skills

一套在真实日常工作里打磨出来的 AI 智能体技能（Agent Skills）集合：每个技能是一个目录，核心是 `SKILL.md`，写清触发条件、流程、边界和验收方法。目标不是堆提示词，而是让智能体少犯重复错误、交付前自查、说清未验证项。

共 **46 个技能**。

## 安装

把需要的技能目录复制到你的智能体技能目录即可，例如：

```bash
cp -r skills/x-reader ~/.claude/skills/
# 或复制到 Muse / Codex 等支持 SKILL.md 的工具的技能目录
```

带 `scripts/` 的技能（如 x-reader）为 Python 标准库零依赖；其余多为纯方法论文档。

## 技能清单

### 智能体协作与可靠性

- [`attachment_grounding`](skills/attachment_grounding/)
- [`automation_delivery`](skills/automation_delivery/)
- [`context-engineering`](skills/context-engineering/)
- [`deadline_count_check`](skills/deadline_count_check/)
- [`email-sweep-complete-coverage`](skills/email-sweep-complete-coverage/)
- [`email_task_dispatch`](skills/email_task_dispatch/)
- [`external-model-crosscheck`](skills/external-model-crosscheck/)
- [`external_package_review`](skills/external_package_review/)
- [`muse-operations`](skills/muse-operations/)
- [`proactive_no_repeat_ask`](skills/proactive_no_repeat_ask/)
- [`scheduling_calendar_destination`](skills/scheduling_calendar_destination/)
- [`skill-evaluation-security-reliability`](skills/skill-evaluation-security-reliability/)
- [`third-party-tool-claim-audit`](skills/third-party-tool-claim-audit/)
- [`visual_build_acceptance`](skills/visual_build_acceptance/)
- [`web_share_delivery`](skills/web_share_delivery/)
- [`security-audit`](skills/security-audit/)
- [`find-skills`](skills/find-skills/)
- [`darwin`](skills/darwin/)
- [`memory-curator`](skills/memory-curator/)
- [`caveman`](skills/caveman/)
- [`grill-me`](skills/grill-me/)
- [`karpathy-guidelines`](skills/karpathy-guidelines/)

### 工作与生活

- [`job_application_screening`](skills/job_application_screening/)
- [`meeting_dictation_intake`](skills/meeting_dictation_intake/)
- [`staff_roster_scheduling`](skills/staff_roster_scheduling/)
- [`data-analysis`](skills/data-analysis/)
- [`shopping-coupon-eligibility`](skills/shopping-coupon-eligibility/)
- [`gaoqingshang`](skills/gaoqingshang/)
- [`nuwa`](skills/nuwa/)
- [`last30days`](skills/last30days/)

### 图像视频与游戏

- [`batch_image_gallery`](skills/batch_image_gallery/)
- [`imagegen`](skills/imagegen/)
- [`paid-generation-credit-guardrails`](skills/paid-generation-credit-guardrails/)
- [`asset-license-audit`](skills/asset-license-audit/)
- [`badminton-physics`](skills/badminton-physics/)
- [`game-acceptance`](skills/game-acceptance/)
- [`phaser-core`](skills/phaser-core/)
- [`playwright-interactive`](skills/playwright-interactive/)
- [`scale-zoom-shot`](skills/scale-zoom-shot/)
- [`blender-mcp`](skills/blender-mcp/)
- [`godot-mcp`](skills/godot-mcp/)
- [`unity-mcp`](skills/unity-mcp/)
- [`gamref-mcp`](skills/gamref-mcp/)
- [`free-music`](skills/free-music/)

### 工具与文化

- [`x-reader`](skills/x-reader/)
- [`zhuyou`](skills/zhuyou/)

## 设计原则

- 先核实再动手：附件、数据源、许可证、到期日都先查证，不凭印象。
- 交付带证据：截图、实测、回放日志；没验证就明说未验证。
- 边界写死：哪些能自动做、哪些必须用户确认，技能里写清。
- 不拿替代品冒充：做不到就说卡在哪。

## 许可证与来源

本仓库自写内容以 MIT 许可证发布（见 LICENSE）。少数技能的方法论适配自公开开源项目，已在各自 `SKILL.md` 内注明来源（如 caveman、security-audit、nuwa、darwin、find-skills、grill-me、karpathy-guidelines、last30days、memory-curator、muse-operations），其原项目权利归原作者。第三方引擎/原文类技能（Anthropic 文档技能、HyperFrames、Apple HIG、AGPL 占星引擎等）未收录进本仓库，请到原项目获取。

## 免责声明

技能为个人实践整理，使用前请结合自己的工具与场景审查；涉及健康、财务、求职的技能不构成专业建议。
