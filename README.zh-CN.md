# 界面即世界

让 Agent 把界面做像样的 skill。AgentSkills 格式，Claude Code / OpenClaw 等都能装，脚本只用 Python 标准库，MIT 协议。

[English](./README.md) | **中文**

## AI 做的页面，一眼就能认出来

主屏永远是导航栏加卡片列表加五个 tab：紫蓝渐变、每张卡片一个彩色图标、空态一句「暂无数据」。这不怪哪个模型，不加约束时大家都会落回这个均值。

这个 skill 只教一句话：动手之前先问，这个产品管的那件事，在现实里长什么样？

一天是一条有长短的线，做饭是灶台上前后有序的几口锅，旅行是地图上走过的路线。界面从那个形状里长出来，控件是后来才加的。

这句话不是品味主张。把 2025、2026 两届 App Store Awards 的入围作品全部拉出来，90 个 App、1572 张商店截图逐张看下来，做得出色的主屏几乎从不是列表。规律和反模式清单都写进了 skill：装上之后，Agent 出任何界面之前会先摆三个结构不同的方向让你挑，交付之前会逐屏截图挑自己的毛病。

## 改造前后

zhiying（视频知识库）V1.4.0 真实发布版本，同一道「任务台」需求：

| 改造前 | 改造后 |
|---|---|
| ![before](docs/images/before.png) | ![after](docs/images/after.png) |

改了三处。主题色从产品的印章 logo 里采，蓝换成朱砂红，颜色从此有出处。空态从一行灰字换成管道时间线，第一次打开就知道提交链接之后会发生什么。统计卡去掉彩色边框，0 不再用颜色喊叫，运行中的任务才许用红。

运行中状态：

![running](docs/images/running-state.png)

完整四轮打磨记录在 [zhiying v1.4.0 发布批次](https://github.com/zhiying-platform/zhiying/releases/tag/v1.4.0)。

## 工作流

```
0. 定模式与范围   新做先定表面模式（说服/操作/阅读/沉浸）定野心；改既有走改进动词，先读 gate 文件
1. 问现实形状     这件事在物理世界是什么形态？（找不到就先问用户）
2. 三方向先行     最佳设计师 / 现实参照 / 风格轮盘 ×2 → 六候选方向卡 → 三版真实初稿，摆出来就停
3. 借一层不借一身 参考拆三层：问题(不可借) / 机制(可借) / 表达(必须从自己题材重新长)
4. 该是图放真图   禁 emoji/手绘SVG/灰块顶替；生图来源按环境降级链
5. 打磨环         逐屏截图 → 写下最伤三处 → 改 → 再看，初稿 1 轮、正式版 2+ 轮
6. 门禁自检       地板(不可豁免) / 反射(可豁免须留痕) / 收尾(不阻塞) 三级判定，
                  CSS 首行写决策戳；量化阈值见 references/gates.md
```

详细手册：[三方向门](references/directions.md) · [八范式](references/paradigms.md) · [打磨环](references/polish-loop.md) · [门禁与量化阈值](references/gates.md) · [反 AI 味红线](references/redlines.md)。

## 安装

```bash
git clone https://github.com/Agent-AI-Skills/interface-as-world.git ~/.agents/skills/interface-as-world
```

或者 `npx skills add Agent-AI-Skills/interface-as-world`。

Claude Code 想和 OpenClaw 共用一份：

```bash
mklink /J "%USERPROFILE%\.claude\skills\interface-as-world" "%USERPROFILE%\.agents\skills\interface-as-world"
```

没有依赖要装。三个脚本只用 Python 标准库。

## 三个脚本

**shot.py**：打磨环的逐屏截图。Chrome/Edge 157 之后 `--screenshot` 旗标和 `--remote-debugging-pipe` 都静默失效（实测无报错无输出），这个脚本走 TCP 调试端口加裸 WebSocket，纯标准库。顺带避了「`--user-data-dir` 用相对路径会让无头浏览器启动即死」的坑。

**ledger.py**：外观账本。记下每个项目交付过的样子，下次开工前查重，防止三个方向挤在同一家族。用户的品味表态逐字记，标清适用范围。

**gatecheck.py**：门禁文件齐备性检查。「缺门禁文件 = 某步被跳过」，这个脚本让该检查在交付时机械化（`python gatecheck.py <project> --new-design`），不靠执行者自觉。

**tests/triggers.md**：frontmatter `description` 的路由回归集——改动 description 前后各走一遍，防止路由悄悄劣化。

**tests/comparison-prompts.md**：质量回归集——同一段冻结的 brief 装与不装各跑一遍，用例从真实项目里填，让门禁与红线的改动用产出差异来评判，而不是凭感觉。

## 八范式

| # | 范式 | 一句话 |
|---|---|---|
| 01 | 界面即世界 | 整屏是一个场景或实物，功能是场景里的东西 |
| 02 | 签名物件 | 全 App 一个自造控件，截图一看就认得，做到 120% |
| 03 | 时间有形状 | 一天、一周、一段旅程是有起伏的图形，不是列表 |
| 04 | 一套语义色 | 颜色只回答一个问题，同一个颜色到哪都是同一个意思 |
| 05 | 内容当主角 | 拿掉所有界面元素只剩内容，这一屏还成立吗 |
| 06 | AI 落在物上 | 智能结果出现在用户本来就要看的东西上，不另开对话框 |
| 07 | 角色承载状态 | 用角色的样子表达状态，数字退后 |
| 08 | 可达性定形式 | 先为最吃力的用户做，版式就定了，所有人都更好用 |

App 界面总结的，搬到网页同样成立。

## 来源

范式与打磨环的思路参考了 [huashu-design](https://github.com/alchaincyf/huashu-design)（MIT）；三级门禁与量化阈值借鉴 [hallmark](https://github.com/Nutlope/hallmark)（MIT）；表面模式（Persuade/Operate/Read/Experience）、「brief 优先与权威序」「精修保身份/重设计换世界」与改进动词借鉴 [impeccable](https://github.com/pbakaus/impeccable)（Apache-2.0）；「同项目后续轮次不重复提问」的项目绑定行为参考了 [open-design-skill](https://github.com/sugarforever/open-design-skill)；风格刻度（五个拨盘）与模糊词防火墙借鉴 [OJO Design Skills](https://github.com/touchine-ojo/OJO-Design-Skills)（MIT）的理念。机制均在本项目的工程实战中按自身范围独立重写与验证。huashu-design 管怎么造（样张库、导出链），hallmark 管怎么查（渲染门禁），impeccable 管评审词汇，这个 skill 管怎么想，四者可以同时装。

## 适合 / 不适合

适合：App 原型、落地页、Dashboard、PPT、信息图、小红书图文、App Store 宣传图——以及生产级 Web App 的界面设计与评审。

不负责：替你搭组件架构、接后端、写业务逻辑。设计方法用到生产级界面上照常成立，但工程实现是另一门手艺。

## License

MIT。
