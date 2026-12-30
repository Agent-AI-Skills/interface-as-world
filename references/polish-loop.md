# The polish loop: look, nitpick, fix, look again

The first version is only a draft. The gap between sitting back down to look, spotting what is wrong, fixing it, and looking again — versus shipping what you just wrote — is one quality tier, for the same model.

## Improvement verbs (existing deliverables)

For work that already exists (router: SKILL.md, "Improving existing work"). One verb per pass, and every verb ends in the same loop: screenshot → three worst problems → fix → look again.

- **critique** — the eight questions below, plus the fresh-context review when available. The reviewer returns a verdict (rebuild / fix / ship) and, when scoring, a 1–5 grade on the weak axes from gates.md's six pre-build questions. You execute the fixes; you do not argue with the rubric.
- **audit** — walk `gates.md` and `redlines.md` item by item against the rendered screenshots. The output is a waiver list with named gates, not opinions.
- **bolder** — amplify what the design already owns (the signature object, the one boldest move from its direction card) to 120%; add one new bold move only if the brief has room. Boldness lands in structure and scale, not decoration.
- **quieter** — delete template decoration first (redlines #5), then one layer of color or weight per pass; stop while hierarchy still survives the squint test.
- **distill** — remove elements until the information gets clearer, not the page thinner; every deletion states what got clearer.
- **clarify** — copy only: what the product does, in its own nouns, against the copy blacklist. No layout changes in the same pass.

Refinement preserves; redesign replaces (SKILL.md). A verb that would swap out the incumbent identity is a redesign — say so and get consent first.

## How to look

```bash
python "$IAD/scripts/shot.py" <page.html>          # per-screen full-size screenshots, into polish/<name>/round-N/
```

- **Always open the per-screen original images.** A whole-page long screenshot squeezed into one view blurs type and spacing; problems stay invisible.
- Decks do not scroll: one page per screen, shot and reviewed page by page. Animations are judged on keyframes.
- The facts the script prints (graphics per screen, text volume) only tell you where to look first; they never replace looking.
- Runtimes without vision: run the script for facts, walk `redlines.md` item by item, and honestly deliver as "no visual polish this round" with the screenshot paths.

## What to look at (eight questions)

Each round, write the **three worst problems** into `polish-log.md` (which screen, which element, what is wrong):

1. **First-screen three seconds**: can someone who has never seen the project tell what it is and who it is for? Does something unique to this subject's world appear in the first glance?
2. **Hero material**: is the card's hero material actually there? Does the page introducing an app show the app's UI? Does the data page turn data into the picture?
3. **An event per screen**: does every screen have something that stops the scroll, or is it "small heading + three cards" all the way down?
4. **Hierarchy**: squint at each screen — is the most important thing what pops first?
5. **Craft**: alignment, spacing rhythm, orphan words, ugly wraps, overflow, broken images, elements that do not match the set.
6. **Phone**: ask the same questions again narrow — not "it did not break", but "does it look designed on a phone too".
7. **Against the direction card**: did the rules in "what was borrowed" actually land? Where did they drift?
8. **Remove one thing**: what could you delete and make this screen better?

## What to fix

One round fixes only the three worst problems, then screenshot and look again. Never fix a dozen things in one round — you cannot tell which change did what, and you break good things. Structural problems first (first screen fails, hero material missing, whole page generic), then craft.

**A screen that stays generic however you look at it: rebuild it**, do not patch. Before rebuilding ask: what would a top studio have spent three more days on, on this screen?

## How many rounds

| Stage | Rounds |
| --- | --- |
| Each of the three drafts | 1 (drafts exist to pick a direction; this round is not skippable) |
| Final version | at least 2, until a careful pass finds no three problems — usually 3–5 |
| User in a hurry | 1, and say so at delivery |

Still making big changes at round 5 = the problem is in direction or structure, not polish: stop, present what you see and two candidate fixes.

Every round's screenshots stay. At delivery, show round-1 and final first screens side by side — the user sees what changed.

## Fresh-context review (borrowed from hallmark)

When available, hand the screenshots to a reviewer who **did not take part in the build** (a subagent or another session), with only the screenshots and the page URL — no direction card, no polish log. Self-review has a blind spot: you know what you meant to make, so you stop seeing what you actually made. The reviewer returns a verdict (rebuild / fix / ship); you execute the fixes and grade yourself.

## Verification budget (borrowed from hallmark)

Verification is spend, not free: one batched inspection + one fix batch, at most one confirming round; every added review costs one more fix batch. The loop's round cap (final version 3–5 rounds; big changes at round 5 mean a direction problem) is the hard budget wall.

## No vision available

A runtime that cannot read screenshots cannot truly polish — but do not skip: run the script for facts, walk `redlines.md` item by item, and say honestly "this version had no visual polish" with the screenshot paths.

## polish-log.md template

One block per round, appended in order; the round number and stage make the loop history auditable (gatecheck.py checks the file exists and warns if no round is ever named):

````markdown
# polish-log · <project>

## round <N> · <stage: draft A/B/C / final> · <date>
- screen <name>: <element> — <what is wrong>
- screen <name>: <element> — <what is wrong>
- screen <name>: <element> — <what is wrong>
- lens this round: <critique / audit / bolder / quieter / distill / clarify / build>
- fixed: <one line per fix, so the next round can tell which change did what>
- verdict: <fix again / ship>   (final version: fresh-context reviewer verdict if available)
````

Every problem names the screen, the element and what is wrong — "looks generic" is not a problem; "hero material missing on screen 2" is.
