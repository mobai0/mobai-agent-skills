# Phaser 3 游戏开发核心

## 定位与选型

- 把 Phaser 3 用在 2D 或 2.5D 网页游戏，WebGL 渲染并带 Canvas 回退，桌面与移动浏览器都能跑。

- 先判断是否真的需要 Phaser。已有 Three.js 3D 场景只缺 2D 小游戏层时，先评估在现有工程内加 2D 层，不要为用框架推倒重写。

- 引入前查版本与许可证。Phaser 官方仓库为 MIT 许可证，见 https://github.com/phaserjs/phaser/ ，引入时保留许可证声明并记入项目资产台账。

- 写 API 前查官方文档，不凭记忆编造。精灵见 https://phaser.io/oss/docs/phaser/concepts/gameobjects/sprite ，物理见 https://phaser.io/oss/docs/phaser/concepts/physics 。

## 场景与资源

- 按状态拆场景，如 Boot、Preload、Menu、Game、UI。每个场景自带显示列表、输入、物理世界与相机。

- 在 `preload()` 只加载本场景需要的资源，大图与音频分场景延迟加载，首屏资源控制在移动网络可接受范围。

- 用纹理图集 `this.load.atlas(key, textureURL, atlasURL)` 合并小图，减少纹理切换。真人精灵图按角色和姿态分组打包。

- 在 `create()` 建对象、动画与输入，在 `update(time, delta)` 只做每帧逻辑。不要在 update 里创建对象或重复加载贴图。

- 场景切换用 `this.scene.start(key)`，并行 UI 用 `this.scene.launch(key)`。切换前清理定时器与事件监听，防止旧场景逻辑残留。

## 精灵与动画

- 静态图用 Image，可动画对象用 Sprite。官方文档说明 Sprite 每帧推进动画，比 Image 略费性能，纯背景不要用 Sprite。

- 用 `this.anims.create(config)` 建全局动画，`sprite.play(key, true)` 播放，第二个参数避免重复重启动画。

- 动画帧率按动作定，移动类 8 到 12 帧每秒足够。帧太密加贴图体积，帧太疏显跳变。

- 统一精灵锚点与脚底基准。同一角色各姿态图高度和脚底位置对齐后再入图集，否则切换时身高瞬跳。

## 真人精灵经验（来自网页游戏项目）

- 人物面片永远正对镜头。3D 场景里精灵平面随朝向旋转会转到边缘对镜头，人变成一条竖线，这是实测过的坑。

- 锁定半区视图。近端角色永远背身、远端永远正身，侧身图只在触球或动作窗口短暂出现，视图切换降到每拍至多一次。

- 移动中锁定单一准备姿态，只平移加重心起伏。姿态只在击球、停稳、发球等明确事件切换，不按朝向角频繁切换正侧背。

- 切换加迟滞与最短停留。同姿态换视图停留至少 0.2 到 0.3 秒，来回跳 A-B-A 要有更长迟滞，挥拍动作可以抢占。

- 位置做渲染插值，与逻辑步长解耦。逻辑位置跳变时渲染层平滑跟随，站位重置用有限速度滑行，不瞬移。

- 朝向角限速平滑，常规转身不超过约 360 度每秒，急转不超过约 540 度每秒。朝向只影响动作选择，不直接驱动视图频繁切换。

- 交叉淡化要短且只留一层。多层淡化叠加会出残影，关键切换直接切或 60 毫秒内完成，任一时刻至多一个清晰人影。

- 降速治不了抽搐。抽搐根源是离散贴图切换乘频繁触发乘低帧率，先量切换次数与位移跳变再改，不要先调速度。

## 纹理图集与固定尺寸缩放（2026-12-22 每日学习采纳，91 分）

- 同屏出现的精灵打包进同一纹理图集。同屏对象共用一张图集时可合批绘制、减少纹理切换与 draw call；按场景与同屏组合打包，不要把全游戏塞进一张超大图集拖慢首屏。来源：https://phaser.io/oss/docs/phaser/concepts/animations ；https://www.glitchless.gg/phaser-performance-optimization.html

- 图集帧统一锚点、脚底基准与显示尺寸后再打包。帧间尺寸和基准不一致会在切换时跳变，抽搐问题先查这里。

- 游戏逻辑用固定设计尺寸，显示层整体缩放适配。用 Scale Manager 的 FIT 模式等比缩放并居中，坐标、碰撞与 UI 布局都按设计尺寸写，不随窗口尺寸逐个重排；竖屏游戏以 390×844 一类基准验证，留边用背景填充不拉伸画面。

- 缩放后复查触控坐标与文字清晰度。整体缩放不等于免验：按钮点击区、最小字号在最小目标屏幕上仍要可点可读。

- 验收时记录图集数量、单张尺寸、纹理总量与 draw call 前后对比，写进验收报告，不只说“优化了”。

## 物理

- 默认用 Arcade Physics，轻量快速，刚体是矩形或圆形，适合大多数 2D 玩法。需要复杂形状与约束时才用 Matter。

- 在游戏配置里声明物理系统，如 `physics: { default: 'arcade', arcade: { gravity: { y: 900 } } }`，场景可覆盖设置。

- 用 `this.physics.add.sprite(x, y, key)` 一步建带刚体的精灵，背景与装饰不要加刚体。

- 碰撞用 `this.physics.add.collider(a, b)`，触发检测用 `this.physics.add.overlap(a, b, callback)`。调试期开 `debug: true` 看刚体轮廓。

- 球类轨迹不要只靠通用物理。羽毛球等特殊轨迹按 badminton-physics 技能的规格单独积分，物理引擎只管碰撞与触发。

## 输入

- 键盘用 `this.input.keyboard.createCursorKeys()` 与 `addKey`，移动端用 Pointer 事件与虚拟摇杆，不要在手机界面显示键盘提示。

- 输入做缓冲。提前 0.2 秒左右的按键在窗口内生效，手感明显好于必须精准帧按下。

- 同一按钮连点加拦截间隔，防止难度或模式被连跳多级。

## 多点触控防摇杆卡死（2026-12-23 每日学习采纳，90 分）

- 默认只追踪 1 个触摸点，摇杆与技能钮同时按压必须显式开多点：`this.input.addPointer(2)`（按同时触点数定，摇杆 1 指 + 技能钮 1 指至少加 2 个额外指针）。不开多点时第二指按下会抢占或被忽略，表现为移动中按技能没反应或方向卡死。来源：https://tutorialscenter.com/phaser/scale-manager-and-mobile ；https://photonstorm.github.io/phaser3-docs/Phaser.Input.InputManager.html

- 游戏容器 CSS 加 `touch-action: none; overflow: hidden`。前者阻止浏览器把拖动当滚动/缩放手势抢走 pointer 事件，后者防页面被拖出空白；缺了它摇杆拖动会被系统手势打断。

- 监听 `pointerout` / `pointerupoutside` 做状态复位。手指滑出按钮或画布外松开时，摇杆方向、按压态、技能蓄力必须清零回中，否则松手后角色仍朝旧方向跑（方向卡死）。复位逻辑与正常 `pointerup` 共用同一函数，不写两套。

- 触控目标不小于 44px。摇杆感应区与圆形技能钮的实际可点直径（不是图标视觉大小）≥44px，按钮间距留够防误触；缩放适配后在最小目标屏幕复查。

- 验收加双指用例：左手摇杆持续移动中右手连按技能钮、手指滑出画布外松开、双指同时松开，三种情况都不得卡死或丢输入；真机双指验证不可省，无头模拟只算初筛。

## 移动端性能预算

- 限制渲染分辨率。移动端 devicePixelRatio 封顶约 1.25，自适应降质时逐级下调，帧时间持续超标先砍背景视频与装饰层。

- 控制同屏绘制与透明叠加。静态道具合并，背景视频比赛时降帧或暂停，非关键屏共享同一纹理。

- 纹理总量先估算再上线。真人精灵多角色多姿态很容易破百 MB，按显示尺寸出图，不用原图直塞。

- 对象池复用子弹、粒子等高频对象，避免每帧分配。阴影与光照更新节流。

- 性能结论分清模拟与真机。无头软件渲染帧率不代表真机，只报 draw call、纹理量与帧时间分布，真机流畅须用户实测。

## 验收

- 每轮改动跑固定视口截图与状态探针，方法见 playwright-interactive 与 game-acceptance 技能。

- 量化人物平滑。统计每人每秒贴图切换、视图翻转次数、位移跳变峰值，前后对比写进报告。

- 汇报区分已完成、未验证、计划中。没在真机验过就明说，不拿截图好看代替能玩。

## Available connectors

- [外部模型]() for 调用外部模型实现或评审游戏代码，报告用量。

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.
