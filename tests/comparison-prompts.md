# Comparison prompts (quality regression, runs after `triggers.md`)

`triggers.md` checks the frontmatter routes correctly; this file checks the
methodology actually changes the output. Same brief, run twice — once with this
skill installed, once with it removed (or with a bare "design me a landing page"
prompt on a clean agent) — and the two results are the regression anchor.

## Why it exists

Gates, redlines and direction rules are edited constantly. Every edit claims to
improve output; without a fixed brief and a saved before/after pair, an edit can
quietly do the opposite — e.g. a new reflex ban flattening all three drafts into
tidy dullness, the exact failure `directions.md` history lesson 3 warns about.
Walk this file after any rule edit that touches what gets banned, what gets
required, or how the three drafts are picked.

## Case template (fill from real runs, never from imagination)

Each case is one fixed brief plus its two recorded outcomes:

```markdown
## Case <N> · <one-line label> · <date of run>

Brief (verbatim, frozen):
<the prompt text>

Without skill: <what the bare agent produced — look family, what the first
screen did, one screenshot path>
With skill: <look family, the three directions' axes of difference, hero
material, one screenshot path per draft>

What the edit under test should change: <expected delta>
Result: <changed as expected / regressed / no visible effect>
```

Screenshot paths point into the project folders (`<project>/design-demos/`),
not into this repo — this file records where to look, not the pixels.

## Cases

> Empty on purpose. A case without a real run is fiction; fill the first one
> from the next real project that runs this skill against a bare agent on the
> same brief, then extend whenever a gate or redline edit needs re-checking.

## How to run

1. Freeze the brief text; do not paraphrase between the two runs.
2. Run the bare agent first, save its output path, then run with the skill.
3. Judge the delta with the file's own instrument — gates.md thresholds, the
   six pre-build questions, and whether the three drafts still differ on
   structure (not skins).
4. Record the case above, including null results. A rule edit that shows no
   delta three times in a row is a candidate for deletion.
