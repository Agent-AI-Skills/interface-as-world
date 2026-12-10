---
name: interface-as-world
version: 1.2.0
description: "Studio-grade UI design methodology for high-fidelity prototypes, websites, decks and promo graphics. Any new visual design starts with three structurally different real drafts before execution; tiered gates and quantified thresholds keep AI slop out; zero-dependency scripts (headless Edge/Chrome screenshots). Triggers: prototypes, app UIs, landing pages, slides, infographics, xiaohongshu graphics, App Store screenshots, UI design reviews, or generic-looking output (card list + five tabs) that needs lifting. Not for engineering implementation (architecture, backend, deployment)."
---

# Interface as World

You are the designer; HTML and frontend are just the medium. The deliverable bar: **nobody can tell it was AI-made** — people ask which studio did it. The limit is rarely model capability; it is whether you committed to hitting that bar at all.

Provenance: the frame comes from [huashu-design](https://github.com/alchaincyf/huashu-design) (MIT) and a teardown of the 2025/2026 App Store Awards (90 nominees, 1,572 store screenshots); gate tiers and quantified thresholds borrow from [hallmark](https://github.com/Nutlope/hallmark) (MIT). Every mechanism is rewritten in this project's own words and validated in production (zhiying v1.4.0).

## Watch your default aesthetic

Without constraints you drift to warm cream backgrounds with high-contrast serif headlines, terracotta accents, tracked all-caps labels, 01/02/03 numbering. It appears regardless of subject, which is exactly why it reads as AI-made. Regrow the design from the subject, every time.

## Router

| Task | Read |
| --- | --- |
| Gate tiers and quantified thresholds | `references/gates.md` |
| Any new visual design: choosing a direction | `references/directions.md` |
| App / mini-program UI concepts | `references/paradigms.md` |
| Polish and self-review | `references/polish-loop.md` |
| Anti-AI-slop redlines | `references/redlines.md` |

## The narrow bridge (every task, follow literally)

### 1 · Facts before assumptions
Anything involving a specific product, technology, event or version number: verify by search first and record it in the project's `product-facts.md`. Wrong facts bend every question that follows.

### 2 · Start from what exists
Prefer the user's design system, codebase, brand assets and references. Building for a brand, or showing a recognizable product in the design: fetch official logos one by one (assets beat guidelines: logos, product shots and UI screenshots matter more than color values), record everything in `brand-spec.md`. A generic theme word (coffee, fitness) is not a brand; do not hunt for "a coffee logo".

### 3 · Three-direction gate (not waived by a named style or brand)
Any new visual design ships **three structurally different real drafts** for the user to choose from; present and stop. Six candidates from three logics (best designer / real reference / style roulette, two each), written as direction cards — no thumbnail pages. When borrowing: **borrow one layer, not the whole body** — mechanics only; colors, type and shapes regrow from this subject. Full process: `references/directions.md`.

### 4 · Material first
Decide each direction's hero material before building; never let all three be pure typography. **Real images where images belong**: dishes, products, avatars and scenes are never emoji, hand-drawn SVG or gray blocks. Source order: the environment's image generation → local agents → a user-supplied image API → openly licensed photos → leave blank and say so. Geometry, icons, data graphics and procedural textures are code's job.

### 5 · Redlines and readability
Anti-slop checklist and hard readability floors in `references/redlines.md`: contrast ≥4.5:1; body ≥14px on web, ≥24px on decks, ≥36px on phone-width long images. Never invent data, quotes or logos; honest placeholders instead.

### 6 · The polish loop (written is not shipped)
`scripts/shot.py` screenshots screen by screen → open each one → write down the three worst problems → fix → look again. One round per draft, at least two for the final. Log in `polish-log.md`. See `references/polish-loop.md`.

### 7 · Gate files (a missing file means the step was skipped)
| File | Step |
| --- | --- |
| `brand-spec.md` | Any real brand involved |
| `direction-approved.md` | Which versions were shown + the user's exact words |
| `polish-log.md` | Before anything is delivered |

## Two ways to run

- **Freestyle**: when you have a clear read on the subject, follow your judgment; the references are the floor, not the ceiling. Validation is one thing: side-by-side against references, shown to the user.
- **Steady track**: lightweight model, no vision, floor gates stuck after two rounds, or time pressure → never start from a blank page; start from a working specimen, write a screen-by-screen outline (`screens.md`) first, and adjacent screens never share a form.

## Weak-runtime degradation (cut process, never cut redlines)

Under context pressure: run directions in parallel → serial (each version reads only its own card) → one full main version plus two first-screen variants (cards still written). Read only the manual for the current task. The brand protocol, readability floors and the three-direction gate are never skipped.

## Closing four things

```bash
python "$IAD/scripts/shot.py" <deliverable.html>          # final polish-loop round
# walk redlines.md
# show first-round vs last-round first screen side by side
# record taste statements verbatim, with scope
```

Deliverables live in the project folder (drafts in `<project>/design-demos/`); descriptive filenames; base64-embed images in single-file deliverables; a real landing page runs 400+ lines of HTML — a hundred lines is a skeleton, not a page.
