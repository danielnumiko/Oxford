# Typography

Font **families and weights** live in the `Typography` collection; font **sizes**
are fluid and live in the `Breakpoint` collection (`Font/Size/*`), resolving per
breakpoint like all other sizes.

## Families & weights (`Typography` collection)

Three roles, each with a family and a weight token:

| Role | Family token | Value | Weight token | Value |
|---|---|---|---|---|
| Heading | `Heading/Font` | `Inter` | `Heading/Weight` | `Regular` |
| Body | `Body/Font` | `Inter` | `Body/Weight` | `Regular` |
| Caption | `Caption/Font` | `Inter` | `Caption/Weight` | `Regular` |

The neutral master uses `Inter` for all three. **To re-font a fork, change these
six tokens** — Heading, Body and Caption can each take a different family/weight.

> Font family cannot be bound to a variable on a text node's `fontName` in the
> Plugin API — set it as a string (`textNode.fontName = { family, style }`) and
> keep it in sync with the token value.

## Font sizes (`Breakpoint` collection, fluid)

Heading roles map to bracketed size steps. All values interpolate across the
four breakpoints.

| Token | 320 | 768 | 1280 | 1920 | Role |
|---|---|---|---|---|---|
| `Font/Size/6XL` | 36 | 54 | 78 | 105 | Display (above H1) |
| `Font/Size/5XL [H1]` | 32 | 46 | 63 | 84 | H1 |
| `Font/Size/4XL [H2]` | 29 | 39 | 52 | 67 | H2 |
| `Font/Size/3XL [H3]` | 26 | 33 | 42 | 53 | H3 |
| `Font/Size/2XL [H4]` | 23 | 28 | 35 | 43 | H4 |
| `Font/Size/XL [H5]` | 20 | 24 | 29 | 34 | H5 |
| `Font/Size/L [H6]` | 18 | 20 | 24 | 28 | H6 |
| `Font/Size/Base (Body)` | 16 | 18 | 20 | 22 | Body |
| `Font/Size/m` | 15 | 16 | 18 | 20 | Large label / lead |
| `Font/Size/s` | 14 | 15 | 16 | 18 | Small text / caption |
| `Font/Size/xs` | 13 | 13 | 14 | 14 | Fine print / tags |

## Text styles

Composite text styles combine a family + weight + size + line-height:

- **`Header/H1…H6`** — headings, using `Heading/Font` + the matching
  `Font/Size/* [Hn]`, line-height ~1.2.
- **`Body/Base`** — paragraph text, `Body/Font` at `Font/Size/Base (Body)`,
  line-height ~1.6.
- **`Caption/Base`, `Caption/sm`** — captions/metadata, `Caption/Font` at the
  `s`/`xs` sizes, line-height ~1.2.

## Type rules (firm)

- **H1** — page / hero title. **H2** — major section headings. **H3–H6** —
  descending subheads and card titles.
- **Body** — paragraph text (`Body/*`, line-height 1.6).
- **Caption** — labels, bylines, metadata (`Caption/*`).
- **Never hardcode a font size** — bind to a `Font/Size/*` token so text stays
  fluid across breakpoints.
- **Re-fonting is a token change, not a component change** — swap the six
  `Typography` tokens; never restyle individual text nodes.

## Bind a size (Plugin API)

```js
const bp = (await figma.variables.getLocalVariableCollectionsAsync())
  .find(c => c.name === 'Breakpoint');
const vars = await figma.variables.getLocalVariablesAsync('FLOAT');
const h2 = vars.find(v => v.name === 'Font/Size/4XL [H2]' && v.variableCollectionId === bp.id);
textNode.setBoundVariable('fontSize', h2);
textNode.fontName = { family: 'Inter', style: 'Regular' };
```

See [spacing.md](spacing.md) for the vertical-rhythm spacing around headings.
