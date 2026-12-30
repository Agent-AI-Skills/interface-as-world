# Interface as World

A skill that makes an agent's UI look designed, not generated. AgentSkills format — Claude Code, OpenClaw and friends can all load it; scripts run on the Python standard library only. MIT.

**English** | [中文](./README.zh-CN.md)

## AI-made pages, recognizable at a glance

Ask AI for a page and you get a navbar, a card list and five tabs, plus a purple-blue gradient. Every card gets a colored icon, and empty states read "No data". You can tell it is AI-made at a glance — not because it is ugly, but because it has nothing to do with your product; it would fit any project.

This skill teaches one sentence: before building, answer — what does the thing this product manages look like in the real world?

A day is a line with length; cooking is a few pots ordered on a stove; travel is a route walked on a map. The interface grows out of that shape; controls come later.

That sentence is not a taste claim. Pull all nominees from the 2025 and 2026 App Store Awards — 90 apps, 1,572 store screenshots reviewed one by one — and the home screens that work are almost never lists. The pattern, and the anti-pattern checklist, ship inside the skill: once installed, the agent presents three structurally different directions before drawing anything, and screenshots its own work screen by screen to nitpick it before delivery.

## Before and after

zhiying (a video knowledge base) v1.4.0, a real released build, same "task console" brief:

| Before | After |
| --- | --- |
| ![before](docs/images/before.png) | ![after](docs/images/after.png) |

Three things changed. The theme color is sampled from the product's seal logo — blue became cinnabar red, so every color now has a provenance. The empty state went from one gray line to a pipeline timeline, so a first-time visitor knows what happens after submitting a link. The stat cards dropped their colored frames — zero no longer shouts in color; red is reserved for what is running.

Running state:

![running](docs/images/running-state.png)

The full four-round polish record is in the [zhiying v1.4.0 release](https://github.com/zhiying-platform/zhiying/releases/tag/v1.4.0).

## Workflow

```
0. Mode & brief        Pick the surface mode (persuade / operate / read / experience) to set ambition;
                        existing deliverable → one improvement verb, gate files read first
1. Real-world shape    What does this product's subject look like physically? (Ask the user if unclear)
2. Three directions    Best designer / real reference / style roulette ×2 → six cards → three real drafts; present and stop
3. Borrow one layer    Split references into problem (never) / mechanics (yes) / expression (regrow from subject)
4. Real images         No emoji / hand-drawn SVG / gray blocks standing in for photos; image sources by fallback chain
5. Polish loop         Per-screen screenshots → three worst problems → fix → look again; 1 round drafts, 2+ final
6. Gate check          floor (never waivable) / reflex (waivable on record) / finish (never blocks); CSS decision stamp
```

Detailed manuals: [Three directions](references/directions.md) · [Eight paradigms](references/paradigms.md) · [Polish loop](references/polish-loop.md) · [Gates & thresholds](references/gates.md) · [Redlines](references/redlines.md).

## Install

```bash
git clone https://github.com/Agent-AI-Skills/interface-as-world.git ~/.agents/skills/interface-as-world
```

Or `npx skills add Agent-AI-Skills/interface-as-world`.

To share one copy between Claude Code and OpenClaw:

```bash
mklink /J "%USERPROFILE%\.claude\skills\interface-as-world" "%USERPROFILE%\.agents\skills\interface-as-world"
```

Nothing to install. Three scripts, Python standard library only.

## The three scripts

**shot.py**: per-screen screenshots for the polish loop. After Chrome/Edge 157 the `--screenshot` one-shot flag and `--remote-debugging-pipe` both fail silently (tested: exit 0, no output, no file), so this script speaks CDP over a TCP debugging port with a hand-rolled WebSocket — pure standard library. It also dodges the "a relative `--user-data-dir` makes headless browsers die at launch" trap.

**ledger.py**: the appearance ledger. Records the look families each project shipped, checks new builds against recent entries so three drafts never squeeze into one family, and records the user's taste statements verbatim with their scope.

**gatecheck.py**: the gate-file completeness check. A missing gate file means a step was skipped; this script makes that check mechanical at delivery time (`python gatecheck.py <project> --new-design`) instead of trusting the executor's memory.

**tests/triggers.md**: a routing regression set for the frontmatter `description` — walk it before and after any description edit so routing never silently drifts.

**tests/comparison-prompts.md**: a quality regression harness — same frozen brief run with and without the skill, cases filled from real runs, so gate and redline edits can be judged by output delta instead of vibes.

## Eight paradigms

| # | Paradigm | One sentence |
| --- | --- | --- |
| 01 | Interface as world | The whole screen is a scene or object; features live inside it |
| 02 | Signature object | One self-invented control, recognizable from a screenshot, at 120% |
| 03 | Time has shape | A day, a week, a journey is a graphic with rhythm, not a list |
| 04 | One semantic color | Color answers one question; the same color means the same thing everywhere |
| 05 | Content as protagonist | Remove every UI element; if the screen still works, build from there |
| 06 | AI on the object | Intelligence lands on what the user was already looking at, not in a dialog |
| 07 | Character carries state | A character's face expresses state; numbers step back |
| 08 | Accessibility sets form | Design for the most strained user first; everyone benefits |

Summarized from app UIs; it holds on the web too.

## Provenance

The methodology draws on public sources: [huashu-design](https://github.com/alchaincyf/huashu-design) (MIT) for the frame, [hallmark](https://github.com/Nutlope/hallmark) (MIT) for gate tiers and quantified thresholds, [impeccable](https://github.com/pbakaus/impeccable) (Apache-2.0) for surface modes, the brief-wins principle, refinement-vs-redesign and improvement verbs — plus the 90-app teardown that produced the paradigms, and the project-binding behavior for repeat turns, modeled on [open-design-skill](https://github.com/sugarforever/open-design-skill); register dials and the mood-word firewall adapt ideas from [OJO Design Skills](https://github.com/touchine-ojo/OJO-Design-Skills) (MIT). Every mechanism is rewritten in this project's own words and validated in production. huashu-design handles how to make (specimens, export chains); hallmark handles how to check (render gates); impeccable handles the review vocabulary; this skill handles how to think; install them together.

Where this differs: no playwright required (33 scripts there, 2 stdlib-only here), several tested Windows headless pitfalls documented, plus the appearance ledger and the anti-pattern checklist.

## Fits / does not fit

Fits: app prototypes, landing pages, dashboards, decks, infographics, xiaohongshu graphics, App Store screenshots — and UI design work on production web apps.

Does not: component architecture, wiring backends, business logic. Design method carries over to production UIs just fine; engineering is a different craft.

## License

MIT.
