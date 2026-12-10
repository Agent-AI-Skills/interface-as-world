# Redlines: anti-AI-slop and readability floors

AI slop is the default; it happens unless you actively avoid it — and the default changes: 2024 was purple gradients and emoji, 2026 is the "tasteful" version. Banning only the previous generation's slop is fighting the last war.

## The 2026 AI default look

1. **Warm cream background (≈#F4F1EA) + high-contrast serif headlines + terracotta accents (≈#D97757)** — the home every model drifts to. It is not ugly; it just appears regardless of subject, so it reads as "AI-made".
2. Near-black background + one bright accent (acid green / vermilion).
3. Newspaper layout: thin rules, zero radius, dense columns.
4. SaaS card kit: content cut into identical rounded cards, same radius, same gray shadow, gradients as decoration.
5. **Template decoration**: a tracked all-caps kicker above every heading, "A · B · C" middle-dot strings, arrows glued to buttons, one word in the headline recolored or italicized, 01/02/03 numbering on non-sequences, #111 instead of black, mono for small data labels.

**Two kinds, treated differently**: 1–4 are **look families** — popular because they work; using one is not an error, squeezing all three drafts into one family or repeating it across projects is. 5 is **template decoration** — reflexive little moves with no cost to delete; delete unless the brief asked.

## Previous-generation slop (still banned)

- **Purple → pink → blue full-screen gradients**, rainbow gradients, mesh gradients everywhere.
- **Rounded card with a left accent stripe** (`border-left: 4px solid blue`) — the AI-dashboard signature. Emphasis via background contrast, weight/size contrast, hairlines, or no cards.
- **Emoji as decoration**: 🚀⚡✨🎯 before headings, ✅ in feature lists — unless the brand itself uses emoji (Notion, Slack style). No icon library handy: Lucide / Heroicons / Phosphor.
- **Hand-drawn SVG people and animals**: misaligned features, instantly cheap. Geometry, icons, data graphics, contour lines, procedural texture are exempt — often the best hero material pure code can make.
- **Icon overload**: not every heading needs an icon; over-iconed UIs read as toys.
- **Data slop**: invented "10,000+ happy customers", "99.9% uptime", decorative metric cards. No real data → honest placeholder or ask.
- **Quote slop**: invented testimonials and celebrity quotes. None → placeholder or ask.

## Type

- ❌ Overused: Inter (the AI default), Roboto, Arial/Helvetica, plain system stack, Fraunces, Space Grotesk.
- ✅ A display + body pairing with character: serif display + sans body (editorial), mono display + sans body (technical), heavy display + light body (contrast). Google Fonts underdogs: Instrument Serif, Cormorant, Bricolage Grotesque, JetBrains Mono. For Chinese: Source Han Serif/Sans, LXGW WenKai, MiSans — matched to the voice.
- Never invent a font name.

## Color

- Brand colors exist → use them; missing tokens interpolated in oklch (hue does not drift, unlike hsl).
- No brand colors → **sample from the subject**: materials, origin, objects, dominant colors of real photos. Every color carries one sentence of "why this color"; if you cannot write it, you copied a recipe.
- ❌ Never use any model vendor's brand colors as a "safe default" — that is AI-default look rule #1.
- ❌ Dark mode is never a flip. Rework saturation, contrast and accents; if you do not want to do that, do not ship dark mode.

## Layout

- ❌ Bento grid everywhere: only when the information structure truly fits.
- ❌ Big hero + 3-column features + testimonials + CTA, the universal landing formula.
- Whitespace must be composition, not absence of content.

## Readability floors (no style waives these)

| Surface | Body | Labels |
| --- | --- | --- |
| Web | ≥14px | ≥12px |
| Deck (1920×1080) | ≥24px | ≥16px |
| Long image viewed on phone (1080 wide) | ≥36px | ≥28px |
| Phone prototype (390 wide) | ≥16px | — |

Body contrast ≥4.5:1.

## Honest content

Never invent numbers, quotes, logo walls, awards. Missing → honest placeholder (a gray block labeled "illustration 1200×800") or ask the user.

## Copy blacklist (borrowed from hallmark gates 19/63/70)

- **Buzzwords**: seamless, robust, empower, supercharge, elevate, effortless, unlock, unleash, next-generation, world-class, best-in-class, future-proof; Chinese counterparts: 赋能、打造、引领、极致体验、一站式. Say what the product does, in its own nouns.
- **Rebuttal cadence**: "Not X. It's Y." three or more times — an AI signature rhythm.
- **Filler openers**: "Built for the modern team", "In today's digital landscape".
- **Template punctuation**: middle-dot meta strings (A · B · C), arrows glued to button text (Learn more →), decorative status dots.
- **Stock secondary button**: a "Learn more" / "Get started" forever beside the primary — delete it, or replace with the action this page actually needs.
- **The fake send**: a form printing success with no request behind it. Unwired → empty and silent, no pretending.
