---
name: Vina Skomina
description: A family cellar printed as a co-op wine label - straw paper, bottle-green litho ink, one vermilion stamp.
colors:
  straw: "#f2e8b9"
  straw-hi: "#f7efcb"
  green: "#1e3d27"
  green-deep: "#173120"
  green-soft: "#c4cdaa"
  ink: "#17261b"
  ink-soft: "#3c4a36"
  vermilion: "#c23b24"
  vermilion-deep: "#a32e1a"
typography:
  display:
    fontFamily: "Playfair Display, Times New Roman, serif"
    fontSize: "clamp(2.1rem, 1rem + 2.5vw, 3.5rem)"
    fontWeight: 700
    lineHeight: 1.12
    letterSpacing: "-0.01em"
  headline:
    fontFamily: "Playfair Display, Times New Roman, serif"
    fontSize: "clamp(2rem, 1.4rem + 2.4vw, 3.25rem)"
    fontWeight: 700
    lineHeight: 1.08
    letterSpacing: "-0.01em"
  title:
    fontFamily: "Playfair Display, Times New Roman, serif"
    fontSize: "clamp(1.3rem, 1.12rem + 0.75vw, 1.7rem)"
    fontWeight: 700
    lineHeight: 1.08
    letterSpacing: "-0.01em"
  body:
    fontFamily: "Source Serif 4, Georgia, serif"
    fontSize: "clamp(1.06rem, 1rem + 0.25vw, 1.2rem)"
    fontWeight: 400
    lineHeight: 1.6
  subline:
    fontFamily: "Source Serif 4, Georgia, serif"
    fontSize: "clamp(1.1rem, 0.95rem + 0.35vw, 1.3rem)"
    fontWeight: 400
    lineHeight: 1.4
  label:
    fontFamily: "Source Serif 4, Georgia, serif"
    fontSize: "clamp(0.94rem, 0.9rem + 0.15vw, 1rem)"
    fontWeight: 600
    lineHeight: 1.2
rounded:
  field: "2px"
  frame: "22px"
  frame-inner: "17px"
  pin: "50%"
spacing:
  s-1: "0.5rem"
  s-2: "0.75rem"
  s-3: "1rem"
  s-4: "1.5rem"
  s-5: "2.25rem"
  s-6: "3.5rem"
  s-7: "clamp(4rem, 3rem + 5vw, 7.5rem)"
  gutter: "clamp(1rem, 4vw, 2.5rem)"
components:
  button-primary:
    backgroundColor: "{colors.vermilion}"
    textColor: "{colors.straw-hi}"
    rounded: "{rounded.field}"
    padding: "0.7rem 1.6rem"
    height: "48px"
  button-primary-hover:
    backgroundColor: "{colors.vermilion-deep}"
  button-green:
    backgroundColor: "{colors.green}"
    textColor: "{colors.straw}"
    rounded: "{rounded.field}"
    padding: "0.7rem 1.6rem"
    height: "48px"
  button-green-hover:
    backgroundColor: "{colors.green-deep}"
  button-outline:
    backgroundColor: "transparent"
    textColor: "{colors.green}"
    rounded: "{rounded.field}"
    padding: "0.7rem 1.6rem"
    height: "48px"
  nav-cta:
    backgroundColor: "{colors.green}"
    textColor: "{colors.straw}"
    rounded: "{rounded.field}"
    padding: "0.5rem 1.3rem"
    height: "44px"
  field:
    backgroundColor: "{colors.straw-hi}"
    textColor: "{colors.ink}"
    rounded: "{rounded.field}"
    padding: "0.6rem 0.8rem"
    height: "48px"
  price-stamp:
    backgroundColor: "{colors.straw-hi}"
    textColor: "{colors.vermilion-deep}"
    padding: "0.35rem 0.6rem"
---

# Design System: Vina Skomina

## Overview

**Creative North Star: "The Co-op Label"**

Every surface is a piece of printed paper from a cooperative cellar: straw stock with fine grain, set in one bottle-green litho ink, with a single vermilion rubber stamp for the things a visitor can act on or pay. The first viewport is a whole label framed by an engraved double rule with scooped corners; the rest of the page continues the print, alternating straw pages and solid green ink fields. Nothing glows, floats or gradients. Depth comes from ruled lines, plates set on paper and a few soft shadows under things that physically sit on the sheet.

Photographs are not shown raw on the first screen. They are printed as green-ink duotones (dark #1d3a26, mid #8a9270, light #f4ebc2) or set in straw plates with an 8px mount. Density is that of a label: facts in ruled contents rows, prices as stamps, generous but not empty space between sections.

The voice is plain and factual (PRODUCT.md: no superlatives, facts first). The design supports it: price, duration and place always sit in ruled rows beside the choice.

**Key Characteristics:**
- Straw paper ground with grain texture, never flat white.
- One ink (bottle green) for type, rules, fields and frames; one stamp colour (vermilion) for actions, price stamps and form states.
- Double rules (7px) as the structural divider; hairlines for sub-rows.
- Scooped-corner engraved frame for label surfaces.
- Playfair Display 700 headlines over Source Serif 4 text.
- Rubber-stamp motion: a quick scale-and-rotate settle, nothing else.

## Colors

A three-part print palette: paper, ink, stamp. Everything is warm-tinted; green is the only dark.

### Primary
- **Bottle-Green Litho Ink** (#1e3d27): headings, rules, frame borders, outline buttons, input strokes, and the full-bleed green fields (cellar, goods, footer).
- **Vermilion Stamp** (#c23b24): primary action buttons, focus ring, caret, invalid field border. The only warm accent.

### Secondary
- **Pressed Vermilion** (#a32e1a): hover on the primary button, price stamps, error text, text links on straw. Used where vermilion must carry readable text on paper.

### Neutral
- **Straw Sheet** (#f2e8b9): page ground (with paper grain), header, solid-green-field text.
- **Bright Straw** (#f7efcb): raised paper - label cards, inputs, popovers, modal, and the text on vermilion buttons.
- **Deep Green** (#173120): hover on green buttons.
- **Cellar Ink** (#17261b): body text on straw.
- **Soft Ink** (#3c4a36): secondary text, captions, weekday labels.
- **Faded Green** (#c4cdaa): secondary text on green fields.
- Hairlines are the green at 35% alpha on straw and the straw at 40% alpha on green.

### Named Rules
**The One Stamp Rule.** Vermilion marks only what can be acted on or paid for: buttons, price stamps, focus, errors. It never decorates.

**The Ink Budget Rule.** Type, rules and fields are all bottle green or its ink variants. A second dark hue is a different print job and does not belong.

**The Stamp Contrast Rule.** Text on vermilion is Bright Straw (#f7efcb), not Straw, so the stamp reads on its own colour.

## Typography

**Display Font:** Playfair Display 700 (with Times New Roman, serif)
**Body Font:** Source Serif 4 400-700 (with Georgia, serif)

**Character:** A high-contrast engraved headline over a quiet, sturdy text serif: label lettering above, shop-counter copy below. Both are self-hosted.

### Hierarchy
- **Display** (700, clamp(2.1rem, 1rem + 2.5vw, 3.5rem), 1.12): the single H1 on the label, centred.
- **Headline** (700, clamp(2rem, 1.4rem + 2.4vw, 3.25rem), 1.08): section titles and good titles.
- **Title** (700, clamp(1.3rem, 1.12rem + 0.75vw, 1.7rem), 1.08): tier, FAQ and booking headings; mobile nav items.
- **Body** (400, clamp(1.06rem, 1rem + 0.25vw, 1.2rem), 1.6): running text, max 68ch.
- **Subline** (Source Serif 4 400, clamp(1.1rem, 0.95rem + 0.35vw, 1.3rem), 1.4): the line under the H1; offer headings use the same face in regular weight. This is Source Serif 4, not Playfair, by deliberate decision.
- **Label** (600, clamp(0.94rem, 0.9rem + 0.15vw, 1rem)): form labels, buttons, text links, tabular facts.

### Named Rules
**The Counter Figures Rule.** Prices, durations and quantities use tabular numerals and sit in the display face when they are stamps or totals.

**The Uppercase Wordmark Rule.** The only uppercase text in the system is the wordmark (header and footer). Tracking stays at its natural value.

## Layout

A single centred column (`--wrap`: min(1240px, 100% - 2 gutters)) with fluid gutters (clamp(1rem, 4vw, 2.5rem)). Spacing runs on a seven-step scale from 0.5rem to a fluid section pad of 4-7.5rem; sections breathe at s-7, internal blocks at s-4 to s-6.

On viewports 1081px wide and 700px tall or more, the hero is one proportional label sized from a viewport unit (`--u`: the smaller of 1svh and 0.5625vw), so the framed label fills the first screen with the masthead inside it and the green field starting below. Below that, the header becomes a sticky band with a hamburger menu and the hero label flows naturally.

Two-column grids (cellar, terroir, goods, tiers, visit) collapse to one column at 860px; the two-up offer block collapses at 640px with a rule between rows. Contents rows switch from term-and-value columns to stacked at 640px. Page rhythm alternates straw pages and green fields.

## Elevation & Depth

Flat print with a few physical exceptions. Structure comes from double rules, hairlines and a second inset outline on green fields and the modal, never from blur. Shadows exist only for things that physically lift off the sheet.

### Shadow Vocabulary
- **Plate lift** (`box-shadow: 0 18px 36px -22px rgba(0, 0, 0, 0.6)`): photos mounted in an 8px straw plate.
- **Popover lift** (`box-shadow: 0 18px 40px -18px rgba(23, 38, 27, 0.55)`): date and select popovers.
- **Modal lift** (`box-shadow: 0 30px 70px -30px rgba(0, 0, 0, 0.6)`): the dialog over a 62% green scrim.
- **Scrolled header** (`box-shadow: 0 8px 18px -14px rgba(23, 38, 27, 0.55)`): the fixed header after scroll.
- **Floating action** (`box-shadow: 0 10px 24px -12px rgba(23, 38, 27, 0.7)`): the floating booking button.

### Named Rules
**The Sits-On-Paper Rule.** A shadow is allowed only if the element would physically lie on or above the paper (plate, popover, dialog). Cards, rows and fields stay flat and are drawn with rules.

## Shapes

Square-cornered paper with one ornate exception. Controls, plates and cards have 2px radii or none, like die-cut stock. The engraved frame is the single decorative form: a 2px outer rule at 22px radius with `corner-shape: scoop`, and a 1px inner rule inset 5px at 17px. Where `corner-shape` is unsupported it falls back to a 3px radius. Rules are 7px double for structure, 1.5-2px solid for controls, 1px for hairlines. Price stamps are boxed in 2px vermilion and tilted -4 degrees; form status tilts -1 degree. Map pins are the only circles.

## Components

### Buttons
- **Shape:** near-square (2px radius), 48px minimum height, 0.7rem 1.6rem padding, 600 weight Source Serif 4.
- **Primary (stamp):** Vermilion (#c23b24) fill with Bright Straw (#f7efcb) text. The one booking action per view; the hero instance is 56px tall, regular weight.
- **Green:** Bottle Green fill with Straw text for secondary and form submit actions.
- **Outline:** transparent with a 1.5px inset green ring.
- **Hover / Focus:** hover (pointer devices only) darkens to the deep variant over 160ms; active nudges 1px down; focus is a 2px vermilion outline offset 3px.
- **Text link:** pressed-vermilion underlined text, 44px hit height, underline thickens on hover.

### Cards / Containers
- **Label card:** Bright Straw with paper grain, used for tiers, the booking box and the map. Corner style is the engraved scooped frame, padded 1.75-2.5rem. Flat; no shadow.
- **Plate:** an 8px straw mount around a 4:3 photograph with the plate lift shadow.
- **Green field:** full-width bottle-green section with Straw text and a thin pale inset outline.

### Inputs / Fields
- **Style:** 1.5px green stroke, Bright Straw fill, 2px radius, 48px height, Source Serif 4 at body size. Selects and dates are custom buttons that open straw popovers with the same stroke.
- **Focus:** 2px vermilion outline, 1px offset.
- **Error:** the field border and inset ring turn vermilion; error text is pressed vermilion, 600 weight. Placeholder colour is #5a6450.
- **Success / error status:** a bordered rubber-stamp box tilted -1 degree, green for sent, vermilion for failure, animating in with the stamp motion.

### Navigation
- **Wide:** the masthead sits inside the hero frame - wordmark left, links separated by middots, language switch (SL EN IT) with 44px targets, a green Rezerviraj button, all on a 7px double rule. After scroll it becomes a fixed straw band with a drop-in.
- **Narrow:** a sticky straw band; the menu opens as a straw panel with Playfair links, the booking button repeated inside.
- **States:** active and hover are green with underline.

### Contents rows
- A ruled `dl` between 7px double rules: bold green term, tabular value, 1px hairline between rows. The vehicle for visit facts. The green-field variant is "tickets" on straw hairlines with Faded Green values.

### Price stamp
- Bright Straw ground, 2px vermilion border, pressed-vermilion Playfair 700 numerals, tilted -4 degrees, set top-right on a tier card; settles in with a scale and rotate animation on load.

### Offer block
- Two ruled columns inside a 7px double border, each with a regular-weight title, a facts line and the stamped price. It is the hero's signature.

### FAQ
- Disclosure rows on hairlines with a 600 green summary, plus/minus mask icon, and a 7px double rule closing the list.

### Motion
- Ease `cubic-bezier(0.16, 1, 0.3, 1)`. Hero label pastes in (10px rise, -0.35 degree), prices stamp (scale 1.25 to 1, -5 degrees), the header drops in, popovers fade. All animation is off under reduced-motion.

## Do's and Don'ts

### Do:
- **Do** set type, rules and fields in Bottle Green (#1e3d27) on Straw (#f2e8b9) with grain.
- **Do** keep vermilion for actions, price stamps, focus and errors only.
- **Do** put text on vermilion in Bright Straw (#f7efcb).
- **Do** use 7px double rules as structural dividers and 1px hairlines inside rows.
- **Do** print photographs as green duotones or mount them in straw plates.
- **Do** keep every hit target at 44px or more, with a visible 2px vermilion focus ring.
- **Do** give facts (price, time, group size) tabular numerals and place them next to the choice.

### Don't:
- **Don't** use white or cool grey as a ground, or a second dark hue beside the green.
- **Don't** put shadows on cards, rows or fields; reserve them for plates, popovers, the dialog and the floating action.
- **Don't** use gradients, glows or blurred glass.
- **Don't** use vermilion as decoration or for body text on straw (use pressed vermilion for text).
- **Don't** use rounded pill shapes or radii above 2px outside the engraved frame.
- **Don't** invent reviews, ratings or awards (PRODUCT.md evidence rule).
