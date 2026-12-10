# App UI paradigms

> Source: patterns distilled from 90 nominees across the 2025/2026 App Store Awards (the huashu-design community teardown, rewritten in our own words). A reference, not a quota: if the subject grows its own form, use that.

**First question**: what does the thing this app manages look like in the real world? Outstanding apps' home screens are almost never "navbar + card list + five tabs". The interface grows from that shape; controls come later.

## The eight paradigms

### 01 Interface as world
The whole screen is a scene or an object; features are things inside the scene, not controls floating above it. The screen is the back of a camera with the viewfinder set into the body; the interface is a small room and the timer is a piece of furniture.
- Ask: could the home screen be a place or an object? Which object does the user's task map to?
- Do not use for: information-dense scan-and-compare scenes (transaction logs, mail) — a world cannot hold twenty rows of data.
- On the web: the first screen is not "a page introducing the product"; it is the scene of the product working.

### 02 Signature object
One self-invented control or graphic the whole app owns, recognizable from a screenshot alone; everything else can be plain. A progress bar that is one solid pill over tick marks; a focus ring like a gear around the viewfinder.
- Ask: what is the interaction the user touches most every day? Make it 120%.
- Do not use for: copying it onto every screen. It only appears on the thing it governs.
- On the web: one signature interaction beats a little motion on every block.

### 03 Time has shape
A day, a week, a journey is a graphic with length and rhythm, not a list. Tasks are pills on a vertical timeline, length equal to duration; a flight is an arc with light points; a moon calendar is one phase per cell.
- Ask: what shape is this data in the real world? Let the shape speak; numbers step back.
- Do not use for: places where users verify exact numbers (accounting, expenses). Shape for feel; tables for accuracy.
- On the web: pricing, flows, roadmaps and comparisons get a shape before a table.

### 04 One semantic color
Colors answer one question; the same color means the same thing everywhere. Enter a section and the whole background changes, color equal to "where you are"; captions tagged by nature in different colors.
- Ask: what must the user tell apart at a glance? Color does only that one job; everything else stays neutral.
- Do not use for: assigning a color per category when no judgment depends on it.
- On the web: color has exactly one use (status / category / "click here"); decorative color does not count.

### 05 Content as protagonist
The interface itself holds almost no color or shape; everything is given to the content. Off-white, one search box, one wall of images — search by color and the page turns that color; one artwork fills the screen and the interface is one pill in the corner.
- Ask: remove every UI element and leave the content — does the screen still work? If yes, add back from there, only up to "enough".
- Do not use for: products whose content is not good-looking (forms, settings) — then the interface needs its own character.
- On the web: portfolios, media and product pages take background and accents from the content, not a brand palette.

### 06 AI on the object
Intelligence lands directly on the thing the user was already looking at, not in a new dialog. Take one photo and title, description and category fill themselves into the form; say one sentence and get a task card that drops into the timeline.
- Ask: which existing thing should the result land on? How does the user spot it and fix it in one tap?
- Do not use for: "we have AI" as a selling point — star icons, gradient glow, a chat box taking half the screen. Outstanding apps almost never make the chat box the home screen.
- On the web: demo AI by showing the thing after it changed, before and after — never a fake conversation.

### 07 Character carries state
A character's face expresses state; numbers step back. Stress is a face; the bean is knitting while you focus; the parent report leads with "your child is becoming a maker", not numbers.
- Ask: if this state were a face, what expression now? Every look carries one "so do this".
- Do not use for: a mascot glued to a corner as decoration (a character that does not change with data is a sticker); use with care for medical and finance.
- On the web: empty states, loading, success and failure — the four places that suit a stateful character.

### 08 Accessibility sets the form
Design for the most strained user first; the layout is decided, and it is better for everyone. One screen is one button and one blue; the whole product is making sound visible; segmentation built for neurodivergent users serves everyone.
- Ask: what does this screen look like for the most strained user (low vision, one hand, in the sun, mid-run)?
- Do not use for: nothing. This is a starting point, not a style — it pushes toward large type, high contrast, one thing per screen. Exactly right.

## Three more (into every direction)

1. **Type is the voice**: no outstanding app ships entirely in the system default font. Pick the product's speaking voice first, then pair type (display + body, two families, no third).
2. **Copy has a stance**: write what this product alone would say ("We collect nothing. We store nothing. We share nothing."), never "Welcome" or "Get started".
3. **Human words before numbers**: "below normal" next to the metric; "right side" instead of an azimuth. For every number ask: does the user know if it is good, and what to do?

## The reverse checklist (almost absent from outstanding work)

Purple-blue "AI-feel" gradients, a chat box as the home screen, a colored icon on every card, five tabs with equal weight, one system font everywhere, frosted glass everywhere.

## Derived screens

- **Watch**: one big number plus one graphic per screen; state is the full-screen background color.
- **TV**: one image fills the screen, text sits bottom-left, navigation is a small icon rail on the left edge; secondary data is tiny.
- **Spatial**: put the data back into the scene — pitch angle drawn onto the field, exhibits placed into a built environment.
