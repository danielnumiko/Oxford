# Usage — re-theming a fork, composing pages, new components

The primary job this repo supports: **take a duplicate of the Sitekit master and
re-skin it to match a visual reference** (a concept design, a live website, or a
prototype). Work in two layers: a **token re-theme** (swap what the variables
resolve to — every component re-skins itself) and **bespoke front-end design** on
top (push layout, composition and styling to make the site distinctive). Both are
expected. What stays fixed is **function** — a component's behaviour, CMS fields
and variants must match the spec so the Drupal build is unaffected. See the
[Philosophy](../README.md#philosophy--a-starting-point-not-a-template).

## Re-theming a fork from a visual reference

The neutral master is a wireframe. The **brand** re-theme is a token operation:
change what the tokens resolve to and every component re-skins itself. For global
brand values (colour, type, spacing feel) change the **token**, not individual
nodes — otherwise the fork drifts and stops being coherent. (Bespoke front-end
styling to differentiate is a separate, encouraged step — see "Then push the
front-end" below.)

### 1. Duplicate the master
Duplicate `Sitekit with Variables`. Everything below happens in the copy.

### 2. Read the reference
From the concept / live site / prototype, extract: the **brand colour(s)** and
supporting palette, the **fonts** (heading / body), the **feel** of corners,
borders and spacing (tight vs airy), and any **dark theme**.

### 3. Colour — the one-alias re-brand
1. In `Tailwind colours (Primitive tokens)`, **add the brand primitive(s)** you
   pulled from the reference (e.g. a `Brand/Blue 500`, or a full ramp). Keep the
   `Mono/*` and `System/*` primitives.
2. **Re-point `Accent (brand)`** (in `Colours (semantic)`) at the new brand
   primitive, for Light and Dark. That single change flows the brand through
   every component.
3. Adjust the neutral semantic tokens (`Primary BG`, `Type/Heading`, `Type/Body`,
   `Primary/Secondary Border`, `Neutral`) if the reference's greys/contrast
   differ. Leave `System colours/*` unless the reference redefines success/error.
   See [colours.md](colours.md).

### 4. Typography
Change the six `Typography` tokens — `Heading/Font` + `Heading/Weight`,
`Body/*`, `Caption/*` — to the reference's fonts. If the reference's type scale
differs, adjust the `Font/Size/*` values in the `Breakpoint` collection (keep the
`[H1]…[H6]` role mapping). See [typography.md](typography.md).

### 5. Shape & spacing feel
Tune in the `Breakpoint` collection: `Corner radius/*` (sharp vs rounded),
`Borders/*` (hairline vs heavy), and the `Spacing/Scale/*` / `Spacing/Padding/*`
values (dense vs airy). Because these are fluid, set each across all four
breakpoint modes. See [spacing.md](spacing.md).

### 6. Choose variants, don't rebuild
If the reference favours outline buttons, media-left heroes, 3-up teasers, etc.,
select the matching **variant** on the instances. Only build a new component if
the reference needs something the catalogue genuinely lacks (see below).

### 7. Verify by switching modes
Flip the root frame between Light/Dark and across the four breakpoints. If a
component doesn't re-skin, it has a **hardcoded value or a primitive binding** —
fix the binding, don't patch the node.

### Then push the front-end to stand out
The token re-theme gets you on-brand; the differentiation comes from the
front-end. Beyond the tokens, restyle **freely** to match the concept — change
layouts and composition, adjust padding and whitespace, add boxes, borders,
dividers and background treatments, play with overlap and rhythm. Sitekit is a
starting point, not a template; push this as far as the brand or concept wants.

### The one limit — keep function intact
Push styling right up to the line where **function** would change (and start
impacting Drupal config). That line is concrete: the **CMS fields** and
**Behaviour** sections of each component's Confluence spec
([sources-of-truth.md](sources-of-truth.md)) are its functional contract.

- ✅ **Free (front-end):** layout, composition, spacing, padding, colour, type,
  borders, boxes, dividers, image treatment.
- ❌ **Off-limits without back-end consideration:** changing a component's CMS
  fields, behaviour, or what a variant *means*; adding functionality it doesn't
  have; hardcoding a raw hex/px for a *global brand value* instead of the token
  (the fork should stay coherent); renaming the collections/modes/token names
  (keeps forks swappable).

## Composing a page

1. Create a FRAME at 1280, VERTICAL auto-layout, hug height, fixed width.
2. Set **Colours mode** (Light / Dark) and **Breakpoint mode** (1280) on the frame.
3. Drop in instances of Blocks and Slices from their pages.
4. Convert to a COMPONENT (`figma.createComponentFromNode(frame)`).
5. Preview responsively as instances at 320 / 768 / 1280 / 1920.

## Choosing the right token

| You need… | Bind to |
|---|---|
| Heading colour | `Type/Heading` |
| Body colour | `Type/Body` |
| Themed/brand surface | `Primary BG` (or `Accent (brand)` for the accent itself) |
| Muted surface | `Secondary BG` |
| A border | `Primary Border` / `Secondary Border` |
| The accent colour directly | `Accent (brand)` — never a primitive |
| A button | the `Button` SET (`Primary/Secondary` × `State`) |
| Reflowing column width | `Spacing/Column layouts/N-N-N-N` |
| Vertical spacing in a stack | `Spacing/Scale/*` |
| Section padding | `Spacing/Padding/Slice top bottom padding`, `…/Container padding (Margin)` |
| Heading size | `Font/Size/* [Hn]` |
| Corner radius | `Corner radius/Button` or `…/Teaser` |

## Building a new component (only when the catalogue genuinely lacks it)

First check it's *really* new: a different **layout or styling** of an existing
component is front-end freedom, not a new component (see the Philosophy in the
[README](../README.md#philosophy--a-starting-point-not-a-template)). Build a new
component only when the **function** itself is missing.

0. **Confirm before building.** A new component is an addition to the system —
   ask first. A genuinely new *functional* component (new behaviour or CMS
   fields) needs back-end/spec consideration, not just design.
1. **Put it on its own page**, in the section it belongs to (Blocks / Slices /
   etc.), matching the file's existing page structure.
2. Build at 1280 with auto-layout; bind **everything** to tokens — widths to
   `Spacing/Column layouts/*`, padding/gaps to `Spacing/*`, colours to semantic
   tokens, text to `Font/Size/*` + `Typography`, radius to `Corner radius/*`,
   borders to `Borders/*`. Nothing hardcoded.
3. If it repeats, split into a wrapper + `Molecule`.
4. Build `Default` fully tokenised, then duplicate → `State=Hover` / `Pressed` /
   `Disabled`, rebinding to the matching state tokens
   (`Button/*/Hover/*`, `Global interactions/*`).
5. `figma.combineAsVariants([...], parent)` and name the axes per
   [components.md](components.md).
6. **Flag it clearly as a new addition** — never present it as an existing
   Sitekit component.

## Don'ts

- ❌ Don't bind components to primitives (`Mono/*`, `System/*`) — go through
  semantic tokens. Only `Accent (brand)` touches a brand primitive.
- ❌ Don't use `Accent (brand)` for text — text uses `Type/Heading` / `Type/Body`.
- ❌ Don't hardcode px for spacing / font size / radius — use fluid tokens.
- ❌ Don't create per-breakpoint copies of a component — one master, fluid tokens
  (add a `768+`-style variant only when layout must restructure).
- ❌ Don't rename collections, modes or tokens in a fork — it breaks swappability.

## Inspecting / dumping variables (Plugin API)

```js
const cols = await figma.variables.getLocalVariableCollectionsAsync();
const all  = await figma.variables.getLocalVariablesAsync(); // all types
// Resolve a variable at a mode, following aliases:
async function resolve(v, modeId) {
  const val = v.valuesByMode[modeId];
  if (val && val.type === 'VARIABLE_ALIAS')
    return resolve(await figma.variables.getVariableByIdAsync(val.id), modeId);
  return val; // {r,g,b} for colours, number for floats, string for typography
}
```

Regenerate `docs/tokens.json` this way after any variable change so the repo
stays an accurate mirror of the file.
