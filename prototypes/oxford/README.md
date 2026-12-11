# Oxford — canvas source

Working files behind the Claude Design canvas
**Oxford UG admissions journey — current state**
(artifact `e80c84f3-9c87-481f-a229-e135dde52874`).

Copied out of a session scratchpad on 11 December 2026, because a scratchpad
is cleared on cleanup and this is the durable reference for Oxford work.

**The live site is the source of truth.** Nothing goes on a board that was not
read off ox.ac.uk or supplied by Daniel. Sitekit and Still Water are
structural reference for the eventual Figma build only — never a source of
values.

## tokens/

`ox_primitives.json` — Oxford's primitive layer and type scale, read from the
live site's computed custom properties. **26 named colour ramps of 11 steps
each (286 values)**: `oxford-blue`, `royal-blue`, `sky-blue`, `cerulean`,
`lavender`, `yellow`, `green`, `ash-grey`, `off-white`, `stone-grey`, `umber`
and the rest. Plus `--f-xs` to `--f-6xl`, each fluid between a min at 320 and
a max at 1920; both ends are kept, and the boards use the max.

This is the layer to build first in Figma. Several colours once recorded as
invented are in here: `#49B6FF` is `cerulean-400`, `#F2F0F0` is
`off-white-100`, `#61615F` is `ash-grey-600`.

| step | at 320 | at 1920 |
|---|---|---|
| `--f-xs` | 12.64 | 14.08 |
| `--f-sm` | 14.22 | 17.6 |
| `--f-base` | 16 | 22 |
| `--f-lg` | 18 | 27.5 |
| `--f-xl` | 20.25 | 34.38 |
| `--f-2xl` | 22.78 | 42.97 |
| `--f-3xl` | 25.63 | 53.71 |
| `--f-4xl` | 28.83 | 67.14 |
| `--f-5xl` | 32.44 | 83.92 |
| `--f-6xl` | 36.49 | 104.9 |

`ox_tokens.json` — the semantic layer: 32 names across six scopes.

| scope | selector |
|---|---|
| default light | `:root,[data-component-theme=light]` |
| default dark | `[data-component-theme=dark]` |
| undergraduate light | `[data-theme=undergraduate]` |
| undergraduate dark | `[data-theme=undergraduate] [data-component-theme=dark]` |
| graduate light | `[data-theme=graduate]` |
| graduate dark | `[data-theme=graduate] [data-component-theme=dark]` |

Live pages set `body[data-theme="undergraduate"]`; the header and footer set
`data-theme="default"`, which is where the Oxford navy and the cyan CTA come
from.

`sitekit_mapping.md` — the lookup from live token to Sitekit variable name,
with what has no counterpart in each direction. For the Figma build.

To refresh any of this: open an ox.ac.uk page, fetch every
`link[rel=stylesheet]`, and read the custom properties. The semantic values
are space-separated RGB triples; the primitives are on `:root`.

## build/

`ox_sheet.py` is the shared stylesheet. It emits, in order: the primitive
layer, the six semantic scopes, a Sitekit alias layer, then the rules.

The aliases are declared in **every** scope rather than once at `:root`,
because a custom property holding `var(--x)` is substituted on the element
that declares it; at `:root` only, it would freeze to the default theme.

Geometry, measured (the live site does not tokenise it): container `.c` is
max-width 1920 with `0 66px` padding; `.g` is 12 columns with a 48px gap;
section rhythm 60 and 93; radii 0, 5, 6, 8, 11.

## Binding (11 December 2026)

Inline literals in the board markup are bound to live names: **6,155 colour
references** use `var()`, and **2,307 font sizes** use `--f-*`.

Colour binds to **primitives**, not semantic tokens, and that is deliberate.
A semantic name means a different colour in each theme scope, so choosing one
for an arbitrary inline style asserts a role that may be wrong. An earlier
attempt did exactly that, and the render diff caught it silently repainting
elements where the scope tracking disagreed with the cascade. A primitive is
the same colour in every scope and cannot do that. Semantic tokens stay in the
stylesheet, on the classes that genuinely have roles: `.btn`, `.u`, `.tag`,
body text, headings.

Left as literals on purpose, so they stay visible as exceptions: 221 colours
and 366 font sizes matching nothing the live site declares.

## Spacing (11 December 2026)

**Oxford does tokenise spacing.** An earlier note here said it did not; that
was wrong, and the mistake is worth remembering: a scan for `--` spacing
custom properties finds nothing, because the scale lives in utility classes.
Read it from the `.mt-fl-*` / `.py-fl-*` rules instead.

There are two scales, and a value off one may be right on the other:

**Fluid** (`--fl-*`), for layout rhythm, built exactly like the type scale as
`calc(Xrem + Y * var(--fluid-bp))`, 0 at a 320 viewport and 1 at 1920:

| step | min | max | step | min | max |
|---|---|---|---|---|---|
| `--fl-3xs` | 4 | 5.5 | `--fl-xl` | 48 | 66 |
| `--fl-2xs` | 8 | 11 | `--fl-2xl` | 64 | 88 |
| `--fl-xs` | 12 | 16.5 | `--fl-3xl` | 80 | 110 |
| `--fl-sm` | 16 | 22 | `--fl-4xl` | 96 | 132 |
| `--fl-md` | 24 | 33 | `--fl-sm-xl` | 16 | 66 |
| `--fl-lg` | 32 | 44 | | | |

**Static** (`--sp-N`, where N is the pixel value), Tailwind's own scale, for
component padding: 2, 4, 6, 8, 10, 12, 14, 16, 20, 24, 28, 32, 36, 40, 44,
48, 56, 64, 72, 80, 96, 128.

Measured live geometry, uniform across pages: `section.c-separator` is **66
top and bottom** (9 of 9 sections on the homepage, 13 of 13 on the UG page);
the `.c-container` gutter is **66**; the 12-column grid gap is **44**.

The boards were snapped to these scales. 2,955 values were already on one and
bound unchanged; 1,384 near-misses from screenshot measurement moved to the
nearest step; 294 section paddings were set to the live 66 rhythm; 22 values
taller than anything Oxford declares were left as literals.

**The crop frames are deliberate and must not be re-fitted to content.** The
page-reproduction boards wrap content in `<div style="height:Npx;overflow:hidden">`.
That N is the designed board height, a window onto a much longer page -- the
`-2` variants are a second window onto the same content, which is why `Main`
and `Main-2` share a content height of 11,891 but differ in frame height.

## audit/

Re-run after any change. `render_diff.py` is the important one: a refactor
must come back with zero differences across all 54 boards.

| script | checks |
|---|---|
| `render_diff.py` | renders every board before and after and diffs 16 paint properties on every element |
| `fidelity_audit.py` | colours, sizes and radii against the live token layer |
| `resolve_colours.py` | every board colour against the full live palette, primitives included |
| `binding_audit.py` | how much of each board is bound vs literal |
| `colour_distance.py` | nearest live token per stray, separating sampling error from invention |
| `page_summary.py` | rolls the above up per canvas page |
| `gar_contrast2.py` | computed-colour contrast against WCAG AA |
| `gar_struct.py` | structural problems |

## boards/

All 54 published boards plus `canvas.json`.

**Not every board can be rebuilt.** Only these have build scripts here:

| page | boards | builder |
|---|---|---|
| 04 Promo patterns | 16 | `patterns.py` + `patterns_build.py` |
| 05 GAR course components | 2 | `gar_head.py` + `gar_body.py` + `gar_build.py` |
| 01 Current state | 9 | none — the HTML is the source |
| 02 Working copy | 9 | none — the HTML is the source |
| 03 Hero + sub-nav options | 18 | none — the HTML is the source |

For those 36, edit the HTML directly and republish.

## Full alignment (11 December 2026)

Every inline literal is now bound. No colour, font size or radius is written
as a raw value in board markup.

The last 193 colours were mapped by role where the role was known and to the
nearest primitive otherwise. Every target is a colour Oxford declares:

| was | now | why |
|---|---|---|
| `#6B7280` x47 | `--ash-grey-600` | Tailwind's default grey used as muted text; ash-grey-600 *is* Oxford's `--body` |
| `#E3E1E6` x48 | `--off-white-200` | hairlines and rules |
| `#30425A` x19 | `--oxford-blue-950` | hero fallback behind a full-bleed image, same as the homepage |
| `#8A5A00`, `#B07D1A` | `--warning-yellow-800/700` | the amber pair keeps its warning role |

214 font sizes were snapped to the nearest `--f-*` step. The hero-options
boards had carried a ladder of their own (13, 14, 16, 16.5, 17, 19, 20, 21,
24, 48, 56), none of them an Oxford step though all within 0.6-2px of one.

70 radii were snapped to the live set (5, 6, 8, 11) and are now `--radius-N`.
**27 pill radii (999px) were deliberately left**: that is the pill idiom, not
a step on a scale, and snapping them would square off every pill button.
`--radius-pill` names it.

Oxford declares no radius custom properties, so `--radius-N` and `--sp-N` are
named after the values the live site uses rather than after an invented scale.

## Known gaps

- The homepage boards (`Main*.dc.html`) were reconstructed without a live
  archive, so a handful of colours, their 18px and 40px type and their 4px
  radius are unverified. The canvas carries a caveat note. The live page is
  reachable, so this can be closed by capturing it.
- The hero-options boards use font sizes off the ladder and radii off the
  scale. They are exploratory options rather than records of the live site,
  so this may be deliberate.
- 221 colour literals and 366 font sizes match nothing live. The worst are on
  the hero options, including `#6B7280`, which is Tailwind's grey and not an
  Oxford colour at all.
