# Trigger regression set

The frontmatter `description` is the only routing surface: an agent that never
opens SKILL.md decides from it alone. Before and after any edit to that
description, walk this list and confirm each case still routes the same way —
a description edit that silently changes routing is a bug, not a tuning.

## Positive — must route here

| Request | Route via |
| --- | --- |
| "做个落地页" / "build a landing page" | landing pages trigger |
| "这个原型太像 AI 做的,提一提" / "make it look designed" | polish request |
| "这张图太普通/太满了" | polish request (too plain / too busy) |
| "review 一下这个页面的视觉" | UI design review → critique/audit verb |
| "给小红书出图文" / "App Store 截图" | surface triggers |
| "这页文案读起来怪怪的" | copy sounds off → clarify verb (copy work IS in scope when the ask is a judgment) |
| "卡片列表 + 五个 tab,太千篇一律" | generic-looking output |

## Negative — must NOT route here

| Request | Why not |
| --- | --- |
| "把按钮 hover 修一下" / "fix the hover bug" | specified bug fix (mechanical) |
| "把标题改成『新版本上线』" | dictated copy swap — the exact words are given; clarify is for copy that sounds off, not transcription |
| "把这个页面部署上去" / "加个支付接口" | engineering implementation |
| "把 HTML 转成 PDF / 导出图片" | format conversion |

## Boundary — route here, mechanical part rides along

| Request | Handling |
| --- | --- |
| "顺手修一下 hover bug,再把整页美化" | mixed ask → this skill owns the design pass; the bug fix happens inside it |
| "改文案,顺便看看语气对不对" | mixed ask → clarify verb |

## How to run

Read the current `description` in SKILL.md, then judge each row as if you were
the routing agent (no other context). Any row flipping side after a description
edit = the edit broke routing; fix the description, not the table. Extend the
list whenever a real mis-route happens in production.
