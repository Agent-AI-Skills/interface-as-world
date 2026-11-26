<div align="center">

# interface-as-world · 界面即世界

**让 AI Agent 做出「认不出是 AI 做的」界面——一套从 90 个 Apple 年度入围 App 里蒸馏出来的设计方法论**

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Skill Format](https://img.shields.io/badge/Format-AgentSkills%20%2F%20Claude%20Code-blue)](https://agentskills.io)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-orange)]()
[![Zero Dependency](https://img.shields.io/badge/Scripts-Zero%20Dependency-success)]()

</div>

---

## 它解决什么问题

AI 生成 UI 的通病：**主屏永远是「导航栏 + 卡片列表 + 底部五个 tab」，一眼 AI 味**。

本 skill 的核心命题只有一句话：

> **先回答「这个产品管的那件事，在现实里长什么样」，界面从那个形状里长出来。**

一天是一条有长短的线，做饭是灶台上的时序，旅行是地图上的路线——出色的 App 主屏几乎从不是列表（这是拆解 2025/2026 两届 App Store Awards 全部 90 个入围作品、1572 张截图后验证过的规律）。

## 实战效果

同一道「任务台」需求，方法论启用前后（zhiying 视频知识库 V1.4.0 真实发布版本，非演示稿）：

| 改造前（AI 默认审美） | 改造后（界面即世界） |
|---|---|
| ![before](docs/images/before.png) | ![after](docs/images/after.png) |

改了什么：主题蓝 → **朱砂红**（从产品印章 logo 同源采色，配色终于「有为什么」）；空态灰色占位 → **卷首语 + 五节点管道时间线**（空态即教程）；彩色边框统计卡 → **语义色纪律**（0 值灰化、运行中才用红）。

运行态（朱砂 = 当前进行）：

![running](docs/images/running-state.png)

完整四轮打磨环迭代记录见 [zhiying V1.4.0 发布批次](https://github.com/zhiying-platform/zhiying/releases/tag/v1.4.0)。

## 工作流（六步，agent 照此执行）

```
1. 问现实形状     这件事在物理世界是什么形态？（找不到就先问用户）
2. 三方向先行     最佳设计师 / 现实参照 / 风格轮盘 ×2 → 六候选方向卡 → 三版真实初稿，摆出来就停
3. 借一层不借一身 参考拆三层：问题(不可借) / 机制(可借) / 表达(必须从自己题材重新长)
4. 该是图放真图   禁 emoji/手绘SVG/灰块顶替；生图来源按环境降级链
5. 打磨环         逐屏截图 → 写下最伤三处 → 改 → 再看，初稿 1 轮、正式版 2+ 轮
6. 反模式自检     紫蓝渐变AI感 / 占主屏聊天框 / 每卡片彩色图标 / 五tab平均用力 → 命中即返工
```

详细手册见 [`references/`](references/)：[三方向门](references/directions.md) · [八范式](references/paradigms.md) · [打磨环](references/polish-loop.md) · [反 AI 味红线](references/redlines.md)。

## 快速开始

**Claude Code / 任意 AgentSkills 兼容 agent：**

```bash
# 方式一：clone 到本地 skill 目录
git clone https://github.com/Agent-AI-Skills/interface-as-world.git ~/.agents/skills/interface-as-world

# 方式二：npx skills 生态
npx skills add Agent-AI-Skills/interface-as-world/interface-as-world
```

Claude Code 用户如需快链（与 OpenClaw 共存）：

```bash
mklink /J "%USERPROFILE%\.claude\skills\interface-as-world" "%USERPROFILE%\.agents\skills\interface-as-world"
```

无需任何安装、任何依赖——核心手册是纯 Markdown，脚本只用 Python 标准库。

## 内置工具（零第三方依赖）

| 脚本 | 用途 | 亮点 |
|---|---|---|
| `scripts/shot.py` | 打磨环逐屏截图 | **纯标准库 CDP 裸实现**：Chrome/Edge 157+ 的 `--screenshot` 一次性旗标与 `--remote-debugging-pipe` 已实测失效，本工具走 TCP 调试端口 + 裸 WebSocket 握手，另实测「`--user-data-dir` 用相对路径会让无头浏览器启动即死」的坑也已规避 |
| `scripts/ledger.py` | 外观账本 / 品味记忆 | 记录每个项目交付过的外观家族，三方向自动查重避免「三版挤同一家族」；逐字记录用户品味表态并标注适用范围 |

## 八范式速查（App 界面 · 搬到网页同样成立）

| # | 范式 | 一句话 |
|---|---|---|
| 01 | 界面即世界 | 整屏是一个场景/实物，功能是场景里的东西 |
| 02 | 签名物件 | 全 App 一个自造控件，截图一看就认得，做到 120% |
| 03 | 时间有形状 | 一天/一周/一段旅程是有起伏的图形，不是列表 |
| 04 | 一套语义色 | 颜色只回答一个问题，同一个颜色到哪都是同一个意思 |
| 05 | 内容当主角 | 拿掉所有界面元素只剩内容，这一屏还成立吗？ |
| 06 | AI 落在物上 | 智能结果出现在用户本来就要看的东西上，不另开对话框 |
| 07 | 角色承载状态 | 用角色的样子表达状态，数字退后 |
| 08 | 可达性定形式 | 先为最吃力的用户做，版式就定了，所有人都更好用 |

## 与 huashu-design 的关系

本 skill 的方法论深度蒸馏自 [alchaincyf/huashu-design](https://github.com/alchaincyf/huashu-design)（MIT, 30k+ star）3.5 版与花叔对 90 个 App Store Awards 入围作品的公开拆解，**全部用我们自己的工程实战重写并实战验证**，不是复制：

- 聚焦「设计决策层」：管做什么样的设计；huashu-design 的样张库/导出链管怎么造出来，二者可组合使用
- 零依赖立场：不要求 playwright（33 个脚本 → 2 个纯标准库脚本）
- 补充了官方没有的 Windows 实测坑位（无头浏览器静默失效三连、相对路径启动即死）
- 内置反模式判定与外观账本记忆系统

## 适用与不适用

✅ App 原型 · 落地页/官网 · Dashboard · PPT · 信息图 · 小红书图文 · App Store 宣传图
❌ 生产级 Web App / 需要后端的系统（那是工程问题，不是设计问题）

## License

MIT — 源自 huashu-design 方法论启发，独立重写实现。
