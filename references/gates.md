# Gates: floor / reflex / finish

The tiered waiver system borrows from hallmark (MIT, Nutlope/hallmark); thresholds are reset for this skill's scope and all rewritten in our own words.

Every gate carries a tier, which decides how much you can argue with it:

- **Floor**: never waivable. What no admired page breaks on purpose — correctness, accessibility, honesty — plus four house rules covering model reflexes. Hit one, rework, no discussion.
- **Reflex**: the default a model falls into without constraints. Waivable with a real reason, but the waiver stays in the deliverable (see the stamp): name the gate and a reason specific to this page. More than 3 waivers in one project means it is not an exception; it belongs in the project's design.md.
- **Finish**: craft detail invisible at arm's length. Answer it; never blocks delivery.

Checked by: **M** static (readable from code), **R** rendered (`scripts/shot.py` screenshots, then judge), **J** subjective (the polish loop's eight questions).

**Craft floor:** read this file immediately before any UI edit, including one-line refinements; skip it only for planning-only work.

## Authority order (when rules conflict)

1. **The user's brief** — pinned aesthetics, era, material, font, palette, brand win over every house rule; waive reflex gates with the stamp and name the brief.
2. **`brand-spec.md`** — real brand tokens beat this skill's defaults (sampled colors, suggested pairings).
3. **House rules** — the reflex list, look-family warnings, quantified thresholds.
4. **Floor gates and readability floors** — nothing above waives these: honesty, contrast, focus-visible, reduced motion.

## Floor list (hit one, rework)

1. Every color and font goes through `:root` tokens. No literal color values or `font-family` outside the token block.
2. Never `transition: all`; animate only `transform` and `opacity`.
3. `:focus-visible` rings appear instantly (no fade-in); every animation has a `prefers-reduced-motion` fallback.
4. No horizontal scroll at any width 320–1920 (`html,body { overflow-x: clip }`; never `100vw` widths).
5. Image-bearing grid tracks use `minmax(0, 1fr)`; display heads use `overflow-wrap: break-word`.
6. Never invent numbers, quotes, logo walls or customer counts (the honesty clause, as a gate).
7. Body contrast ≥4.5:1.
8. The fake send: a form printing success ("Submitted", "Thanks") with no request behind it. Unwired forms stay empty and silent.
9. Pure `#000` and `#fff` never used as colors — tint toward the anchor hue (chroma 0.005+).

## Reflex list (high-frequency; waivers stay on record)

Eyebrow labels and tracked all-caps labels, template punctuation (middle-dot strings, arrows glued to buttons), card inside card, the same hover lift on every card, bounce easing on UI state, hand-drawn browser/OS frames (one frame with real content inside may waive once), mono as costume, one colored word in a heading, every section separated the same way, the AI nav (left wordmark, inline links, right button) built on reflex, motion with no job — every animation must serve feedback, guidance, continuity or brand identity; decorative motion that answers none of these gets deleted, not retuned.

Full spectrum in `redlines.md`; these are the ones most often missed one second before delivery.

## Quantified thresholds (R-rendered; verify with shot.py, then walk one by one)

- The hero is fully visible at 1280×800 without scrolling: headline, one sentence, primary action.
- Any 900px-tall window holds at most ~80 words; the hero is three things: headline, one sentence, actions.
- At 1920 wide the container has a `max-width` (1360–1520) and is centered; gutters ≥120px; column count never grows with width.
- Section gaps ≥120px and not all identical; the space above a heading ≥ 2× the space below it.
- Body measure 45–75ch, ≥16px; median h2 ≥40px measured at 1440.
- Below the hero, photographs cover at most ⅓ of the page; never two photo-led screens in a row.
- One primary button style, one container width, one radius per nesting level.
- Centered heading groups never outnumber left-aligned ones.

## The stamp

Line 1 of the CSS records this build's decisions, so the deliverable carries its own ledger (waivers included):

```css
/* iaw · shape: workbench · real shape: a day as a timeline · signature: duration pills · waive: 47b (one terminal frame, real deploy log inside) · weakest: specificity — first screen reads like any dev tool, swapped in the real deploy log */
```

"weakest" comes from the six pre-build questions below: name the weakest axis and the fix, never invent a weakness.

## Six pre-build questions (score the planned page 1–5; anything under 3, fix before writing)

| Axis | 3 | 5 |
| --- | --- | --- |
| Argument | has a tone | has a claim a reader could disagree with |
| Hierarchy | needs a second look | survives the squint test |
| Execution | two or three loose details | passes the gates first time |
| Specificity | fits the category average | could belong to no other product |
| Restraint | kept one decoration too many | cut something you liked |
| Variety | differs from the last three deliveries on one or two structural axes | shares almost nothing with them |

(The six-question frame borrows hallmark's pre-emit critique; axes and criteria are realigned to our polish loop's eight questions.)
