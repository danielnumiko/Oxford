# Architecture

Sitekit is Numiko's foundational Figma design system. The file
**`Sitekit with Variables`** is the neutral master; every client project starts
by **duplicating** it and re-theming via variables. This doc explains the mental
model that makes that possible.

## The mental model

Sitekit is a **two-axis system** driven by two variable collections:

```
                Breakpoint mode
                (320 / 768 / 1280 / 1920)
                       │
                       ▼
    ─── Spacing/*, Font/Size/*, Corner radius/*, Borders/*,
        Image sizes/* resolve to different px per width ───
                       │
Colours mode ──────► Component renders
(Light / Dark)                 ▲
                               │
    ─── Primary BG, Type/*, Button/*/* resolve to different
        hex per mode, all pivoting on Accent (brand) ───
```

- **`Breakpoint`** sets sizes (spacing, type, radii, borders, column widths,
  image heights) per device width. Four modes: **320 / 768 / 1280 / 1920**.
- **`Colours (semantic)`** sets the visual theme. Two modes: **Light / Dark**.

Set the right mode on the outermost frame of a screen or component instance;
everything inside inherits.

## The four collections

| Collection | Modes | Holds |
|---|---|---|
| `Breakpoint` | 320 / 768 / 1280 / 1920 | All fluid sizes — `Spacing/*`, `Font/Size/*`, `Corner radius/*`, `Borders/*`, `Image sizes/*` |
| `Typography` | Mode 1 | Font family + weight for `Heading` / `Body` / `Caption` (sizes live in Breakpoint) |
| `Tailwind colours (Primitive tokens)` | Mode 1 | Raw constants — `Mono/*` ramp + `System/*` hues. **No brand primitives.** |
| `Colours (semantic)` | Light / Dark | What components bind to — BG/Border/Type + Button state sets |

## How tokens cascade

```
Primitive layer     Mono ramp: Mono/White 50 … Mono/Black 950
                    System hues: System/Red|Green|Blue|Yellow
                              ▼
Semantic layer      Accent (brand) → Mono/Black 950 (Light) / Mono/White 50 (Dark)
                    Type/Heading  → #3d3d3d (Light) / #ffffff (Dark)
                    Primary BG    → #ffffff (Light) / #000000 (Dark)
                              ▼
Component layer     Button/Primary/Default/BG → Mono/Black 950 (Light) …
                    Font size H1  → Font/Size/5XL [H1] = 32 @320, 84 @1920
```

Bind component fills / strokes / dimensions to the **semantic** and **breakpoint**
layers, never to primitives. Brand goes through **`Accent (brand)`** — swapping a
brand is a one-alias change. See [colours.md](colours.md) and
[spacing.md](spacing.md).

## File structure (Figma pages)

```
📔 Cover
🗂 Foundations
  ↪ 🛠️ Colour            colour styleguide
  ↪ 🛠️ Typography        type styleguide + Text component
  ↪ 🛠️ UI                atoms: Button / Icon Button / links / inputs / Tag /
                          Alert / Data table / Date Picker / Divider / Pagination…
  ↪ 🛠️ Icons             ~69 icon components (icon/*)
  ↪ 🛠️ Graphics          Logo, Image placeholder
  ↪ 🛠️ Space and grids   grid + spacing styleguide
🗂 Content types          one Page master each (1280): Homepage / Landing /
                          Content / Listing / News / Blog / Event / Person
🗂 Blocks                 Navigation / Footer / Breadcrumb / Hero (×4) /
                          Social share / Intro / In This Section / Jump links /
                          Alert bar / Related / Filters-Search / Pagination
🗂 Slices                 Content · Teasers · Forms & CTAs · Media (see components.md)
🗂 Misc                   Misc / Playground / Archive  (working pages — ignore)
📖 Annotations & spec guide
```

Each **Content type** page carries a Confluence-synced spec (machine name +
description). See [components.md](components.md) for the full catalogue.

## Component conventions

### Built at 1280, fluid by token

Masters are built at 1280 width. Responsive behaviour comes from **binding
dimensions to fluid tokens** (`Spacing/Column layouts/*`, `Spacing/Padding/*`)
that resolve per breakpoint mode — not from per-width variants. A component only
gets an explicit breakpoint variant when layout must *restructure* (e.g. a
`768+` flag on Navigation, Breadcrumb, Pagination).

### The Slice → Molecule pattern

Most Slices are a **wrapper `COMPONENT_SET`** plus an inner **`Molecule`**
component (the repeating unit — a teaser card, a stat, a process step). The
wrapper handles layout and slice padding; the Molecule is instanced N times and
carries the item-level variants (`Columns`, `State`, `Variant`).

### Variant naming

- `Property=Value` exactly — Figma reads `=` to identify props.
- Multiple props: `Prop1=Value, Prop2=Value` (comma-separated).
- Common axes seen in the file: `State` (`Default`/`Hover`/`Pressed`/`Disabled`/
  `Selected`), `Variant`, `Columns`, `768+`, `Open`, `Selected`,
  `Primary/Secondary`, `Media left/right`.

## Page composition

A screen ("Homepage", "Content Page") is itself a **COMPONENT** — VERTICAL
auto-layout, hug height, fixed 1280 width. Children are instances of Blocks and
Slices stacked top-to-bottom. Content-type pages render as four instances at
320 / 768 / 1280 / 1920 to preview responsive behaviour.

## Theming a section (Plugin API)

```js
const cols = await figma.variables.getLocalVariableCollectionsAsync();
const colours = cols.find(c => c.name === 'Colours (semantic)');
const dark = colours.modes.find(m => m.name === 'Dark').modeId;
frame.setExplicitVariableModeForCollection(colours, dark);
// All children inherit unless they set their own explicit mode.
```

Switching the mode on the root re-renders everything in the new theme. To
**re-brand** (not just re-theme), see the workflow in [usage.md](usage.md).
