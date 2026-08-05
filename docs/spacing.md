# Spacing & grid

All spacing, grid and sizing lives in the **`Breakpoint`** collection and is
**fluid** — every token resolves to a different px value at each of the four
breakpoint modes (320 / 768 / 1280 / 1920). There is no separate fixed "space
scale"; bind to these tokens and layouts reflow automatically when the
breakpoint mode changes.

Four families do the work:
1. **`Spacing/Scale/*`** — general-purpose spacing steps (padding, gaps).
2. **`Spacing/Columns/N`** — the px width of N grid columns at each breakpoint.
3. **`Spacing/Column layouts/N-N-N-N`** — fluid element widths that reflow.
4. **`Spacing/Padding/*`** — purpose-named layout values (margins, gutters, slice padding).

Plus `Corner radius/*`, `Borders/*`, and `Image sizes/*`. Exact values for every
token are in `docs/tokens.json` (`breakpoint`); the tables below are the ones you
reach for most.

## Spacing/Scale (fluid steps)

Use for `itemSpacing`, `padding`, gaps.

| Token | 320 | 768 | 1280 | 1920 |
|---|---|---|---|---|
| `Spacing/Scale/3xs` | 4 | 5 | 5 | 6 |
| `Spacing/Scale/2xs` | 8 | 9 | 10 | 11 |
| `Spacing/Scale/xs` | 12 | 14 | 15 | 17 |
| `Spacing/Scale/s` | 16 | 18 | 20 | 22 |
| `Spacing/Scale/m` | 24 | 27 | 30 | 33 |
| `Spacing/Scale/l` | 32 | 36 | 40 | 44 |
| `Spacing/Scale/xl` | 48 | 54 | 60 | 66 |
| `Spacing/Scale/2xl` | 64 | 72 | 80 | 88 |
| `Spacing/Scale/3xl` | 80 | 90 | 100 | 110 |
| `Spacing/Scale/4xl` | 96 | 108 | 120 | 132 |
| `Spacing/Scale/5xl` | 128 | 141 | 157 | 176 |
| `Spacing/Scale/6xl` | 160 | 177 | 196 | 220 |
| `Spacing/Scale/7xl` | 240 | 265 | 294 | 330 |
| `Spacing/Scale/8xl` | 320 | 354 | 392 | 440 |
| `Spacing/Scale/9xl` | 400 | 442 | 490 | 550 |
| `Spacing/Scale/10xl` | 480 | 588 | 588 | 660 |

## Spacing/Padding (purpose-named)

| Token | 320 | 768 | 1280 | 1920 |
|---|---|---|---|---|
| `Spacing/Padding/Container padding (Margin)` | 16 | 36 | 40 | 66 |
| `Spacing/Padding/Column gap (gutter)` | 16 | 36 | 40 | 66 |
| `Spacing/Padding/Content width` | 288 | 696 | 787 | 1170 |
| `Spacing/Padding/Viewport width` | 320 | 768 | 1280 | 1920 |
| `Spacing/Padding/Viewport height` | 667 | 1024 | 832 | 1200 |
| `Spacing/Padding/50% Width` | 160 | 384 | 640 | 960 |
| `Spacing/Padding/Slice top bottom padding` | 32 | 54 | 60 | 88 |
| `Spacing/Padding/Slice heading padding` | 24 | 27 | 30 | 33 |
| `Spacing/Padding/Atom (Button) height` | 48 | 54 | 60 | 66 |

## Grid — Spacing/Columns/N

At each breakpoint the canvas is a 12-column grid. `Spacing/Columns/N` is the px
width of N columns at that breakpoint.

| N | 320 | 768 | 1280 | 1920 |
|---|---|---|---|---|
| 1 | 9 | 25 | 63 | 89 |
| 2 | 35 | 86 | 166 | 242 |
| 3 | 60 | 147 | 270 | 397 |
| 4 | 85 | 208 | 373 | 552 |
| 5 | 111 | 269 | 477 | 707 |
| 6 | 136 | 330 | 580 | 861 |
| 7 | 161 | 391 | 683 | 1016 |
| 8 | 187 | 452 | 787 | 1170 |
| 9 | 212 | 513 | 890 | 1325 |
| 10 | 237 | 574 | 993 | 1479 |
| 11 | 263 | 635 | 1097 | 1634 |
| 12 | 288 | 696 | 1200 | 1788 |

## Spacing/Column layouts — the fluid widths

**The key innovation.** Each `Column layouts/N-N-N-N` is a float alias that
resolves to `Spacing/Columns/N` at each breakpoint mode. The name is the column
count `@320 - @768 - @1280 - @1920`. Bind a frame's width to one and it reflows
automatically — no per-width variants needed.

| Token | 320 | 768 | 1280 | 1920 | Use |
|---|---|---|---|---|---|
| `12-12-12-12` | 288 | 696 | 1200 | 1788 | Full width |
| `12-12-8-8` | 288 | 696 | 787 | 1170 | Article body width |
| `12-12-10-10` | 288 | 696 | 993 | 1479 | Wide content |
| `12-12-6-6` | 288 | 696 | 580 | 861 | 2-up on desktop |
| `12-6-6-6` | 288 | 330 | 580 | 861 | 2-up on tablet+ |
| `12-12-4-4` | 288 | 696 | 373 | 552 | 3-up on desktop |
| `12-6-4-4` | 288 | 330 | 373 | 552 | 3-up on tablet+ |
| `12-12-3-3` | 288 | 696 | 270 | 397 | 4-up on desktop |
| `12-6-3-3` | 288 | 330 | 270 | 397 | 4-up on tablet+ |
| `50-50` | 320 | 384 | 640 | 960 | Half-and-half split |

There are ~20 column-layout tokens (including `4-4-4-4`, `3-3-2-2`, `6-4-2-2`,
`10-6-4-3`, `12-9-8-8`, `6-3-3-3`, `6-6-4-4`, `12-3-3-3`, `12-4-4-4`). Full list
in `docs/tokens.json`.

## Corners, borders, image sizes

| Token | 320 | 768 | 1280 | 1920 |
|---|---|---|---|---|
| `Corner radius/Button` | 3 | 4 | 5 | 6 |
| `Corner radius/Teaser` | 3 | 4 | 5 | 6 |
| `Borders/Molecule (Button) border` | 2 | 2 | 2 | 2 |
| `Borders/Slice border` | 2 | 2 | 2 | 2 |
| `Image sizes/Full-bleed hero image height` | 213 | 264 | 426 | 640 |
| `Image sizes/1:1 height 3 up` | 85 | 186 | 242 | 311 |
| `Image sizes/9:16 height` | 569 | 391 | 441 | 657 |
| `Image sizes/9:16 width` | 320 | 220 | 248 | 370 |
| `Image sizes/Carousel image height` | 180 | 320 | 426 | 426 |

## How to bind (Plugin API)

```js
const bp = (await figma.variables.getLocalVariableCollectionsAsync())
  .find(c => c.name === 'Breakpoint');
const vars = await figma.variables.getLocalVariablesAsync('FLOAT');
const byName = n => vars.find(v => v.name === n && v.variableCollectionId === bp.id);

frame.setBoundVariable('width', byName('Spacing/Column layouts/12-6-4-4'));
frame.setBoundVariable('itemSpacing', byName('Spacing/Scale/m'));
frame.setBoundVariable('paddingTop', byName('Spacing/Padding/Slice top bottom padding'));
```
