# Colours

Sitekit ships **neutral**. Every colour — primitive and semantic — resolves to
black, white, or a grey. The master is a wireframe: **no brand primitives ship
at all**. A fork introduces brand by adding a brand primitive (or ramp) and
re-pointing one alias; no component ever binds a brand colour directly.

Colour lives in two collections:

- **`Tailwind colours (Primitive tokens)`** — raw constants (one mode). The mono
  ramp plus system hues — nothing else.
- **`Colours (semantic)`** — what components bind to. Two modes: **`Light`** and
  **`Dark`**.

| Mode | Use |
|---|---|
| `Light` | Default — dark type on white |
| `Dark` | Inverted — light type on near-black |

> No `Yellow` / `Resources` modes — those were a client's information
> architecture, not the methodology. A fork adds theme modes only if it needs them.

## Primitive palette

Constants — never themed. A fork swaps these values (or points the semantic
layer at new brand primitives) to introduce brand.

### Mono ramp (the neutral spine)
| Token | Hex |
|---|---|
| `Mono/White 50` | `#ffffff` |
| `Mono/White 100` | `#efefef` |
| `Mono/White 200` | `#dcdcdc` |
| `Mono/White 300` | `#bdbdbd` |
| `Mono/White 400` | `#989898` |
| `Mono/White 500` | `#7c7c7c` |
| `Mono/Black 500` | `#6d6d6d` |
| `Mono/Black 600` | `#5d5d5d` |
| `Mono/Black 700` | `#4f4f4f` |
| `Mono/Black 800` | `#454545` |
| `Mono/Black 900` | `#3d3d3d` |
| `Mono/Black 950` | `#000000` |

> **No brand primitives.** The starter ships none — a fork adds its own brand
> primitive(s) and points `Accent (brand)` at them.

### System hues
`System/Red`, `System/Green`, `System/Blue`, `System/Yellow` (100 / 400–600
steps) — feed the semantic System colours below. See `docs/tokens.json`
(`primitives`) for exact hexes.

## The one thing a fork re-points: `Accent (brand)`

`Accent (brand)` is the single brand pivot. Every brand-coloured slot aliases
through it. In the neutral master it points at the mono ramp:

| Token | Light | Dark |
|---|---|---|
| `Accent (brand)` | `#000000` | `#ffffff` |

**Firm rule:** only `Accent (brand)` may point at a brand primitive. A fork adds
a brand primitive and re-points this one alias at it — the brand then propagates
everywhere. Nothing else touches a brand primitive.

## Top-level semantic tokens

Bind components to these, never to primitives.

| Token | Light | Dark |
|---|---|---|
| `Primary BG` | `#ffffff` | `#000000` |
| `Secondary BG` | `#efefef` | `#6d6d6d` |
| `Primary Border` | `#dcdcdc` | `#4f4f4f` |
| `Secondary Border` | `#dcdcdc` | `#4f4f4f` |
| `Type/Heading` | `#3d3d3d` | `#ffffff` |
| `Type/Body` | `#4f4f4f` | `#bdbdbd` |
| `Neutral` | `#3d3d3d` | `#efefef` |
| `Accent (brand)` | `#000000` | `#ffffff` |

> `Type/Heading` and `Type/Body` are neutral greys, **not** the accent. Type is
> type; `Accent (brand)` is brand.

## System colours

Coloured in both modes (not neutralised), and **not** aliased through
`Accent (brand)` — they must stay semantically meaningful whatever the brand.

| Token | Light | Dark |
|---|---|---|
| `System colours/Focussed Blue` | `#1447e6` | `#2b7fff` |
| `System colours/Error Red` | `#e7000b` | `#fb2c36` |
| `System colours/Success Green` | `#008236` | `#05df72` |
| `System colours/Warning Yellow` | `#d08700` | `#ffdf20` |

## Button token families

Six families, each carrying `Default` / `Hover` / `Pressed` / `Disabled` states
(Binary inputs also `Selected`) across `BG` / `Border` / `Text` / `Icon` /
`Underline or icon` slots:

`Button/Primary` · `Button/Secondary` · `Button/Text link` · `Button/Text input`
· `Button/Tags` · `Button/Binary inputs`

Interactive states also share the `Global interactions/*` tokens
(`Default` `#000/#fff`, `Hover` `#3d3d3d/#efefef`, `Pressed` `#000/#fff`,
`Disabled` `#dcdcdc/#7c7c7c`).

**Worked example — `Button/Primary` across modes:**

| Slot | Light | Dark |
|---|---|---|
| Default/BG | `#000000` | `#ffffff` |
| Default/Text | `#ffffff` | `#000000` |
| Default/Border | `#000000` | `#ffffff` |
| Hover/BG | `#3d3d3d` | `#efefef` |
| Pressed/BG | `#000000` | `#ffffff` |
| Disabled/BG | `#dcdcdc` | `#7c7c7c` |
| Disabled/Text | `#ffffff` | `#3d3d3d` |

The full state matrix for every family (both modes) is in `docs/tokens.json`
(`semantic`).

## Conventions (firm rules)

1. **Bind to semantic, never primitive.** Brand goes through `Accent (brand)`;
   nothing else touches a brand primitive.
2. **`Accent (brand)` is the only brand swap point.** Re-point it per fork.
3. **`Type/Heading` / `Type/Body` are for type only** — neutral greys, never the
   accent.
4. **System colours are never aliased through `Accent (brand)`** — they stay
   meaningful across any brand.
