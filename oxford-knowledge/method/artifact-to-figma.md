# Canvas to Figma: the translation protocol

**Status on Oxford: designed and mapped, not yet executed.** The mapping below
was read out of a real Sitekit fork (Still Water, `mYwZcEQDxd1UzJBfNLATgf`,
11 December 2026) and is verified in that direction. The Figma build itself is
an open thread. Where something is a proposal rather than a reading, it says so.

## The shape of the translation

A canvas board is an HTML document. A Figma component is a node tree. The
translation is not markup-to-node; it is **four parallel correspondences** that
have to be kept in step:

| Canvas | Figma | Notes |
|---|---|---|
| CSS custom property `--x` | Variable in a collection | Name mapping below |
| Theme scope (`[data-theme=graduate]`) | Variable **mode** | Oxford has six |
| `display:flex` / `grid` + gap | Auto-layout + item spacing | Translates cleanly |
| A state (`open`/`closed`, `.ond`) | A **variant** in a component set | Mostly clean |
| `data-block="Name\|numiko:x"` | Component name | This is the join key |

## Colour tokens

Oxford's live names are the source of truth. The Sitekit names are aliases.
`build/ox_sheet.py` declares both in every scope, so a board can be authored
in either naming and the Figma build becomes a lookup rather than a
translation.

| Oxford (live) | Sitekit / Still Water variable |
|---|---|
| `--border` | `Core/Border` |
| `--primary` | `Core/Default` *(proposal)* |
| `--themed-text` | `Core/Foreground` |
| `--accent` | `Core/Foreground strong` *(proposal)* |
| `--body` | `Type/Body` |
| `--heading` | `Type/Heading` |
| `--tag-background` | `Button/Tags/Default/BG` |
| `--tag-text` | `Button/Tags/Default/Text` |
| `--link-underline` | `Button/Text link/Default/Underline or icon` |
| `--button-{state}-{background,border,icon,text}` | `Button/Primary/{State}/{BG,Border,Icon,Text}` |

**The three Core mappings are a proposal, not a reading.** Oxford's `--primary`
is a *ground* and `--accent` is the *brand colour*, which is why they map the
way they do. Confirm before building.

## Modes

Still Water runs **seven flat colour modes** (light, dark, purple, teal, green,
red, burgundy), each with the full token set.

Oxford runs a **3 x 2 matrix**: three themes (default, undergraduate,
graduate), each light and dark. Flattened for Figma that is six modes:

| Mode | `--primary` | `--accent` | `--heading` |
|---|---|---|---|
| default light | `#E0EDF9` | `#1D42A6` | `#1E3E8A` |
| default dark | `#002147` | `#B9D6F2` | `#E0EDF9` |
| undergraduate light | `#EFECFB` | `#1D42A6` | `#1E3E8A` |
| undergraduate dark | `#1D42A6` | `#DED9F7` | `#EFECFB` |
| graduate light | `#F2D25E` | `#15616D` | `#175662` |
| graduate dark | `#15616D` | `#F2D25E` | `#FBF2CA` |

**The trap, and it has bitten twice.** `--primary` is *gold* in graduate light
and *teal* in graduate dark. A section that wants teal on a light ground must
say `var(--accent)`, not `var(--primary)`. The same name means a different
colour per scope - that is what a semantic token is for, and it is exactly what
makes it dangerous to reach for one without knowing which scope you are in.

## What translates cleanly

- **Flex and grid to auto-layout.** A row with a gap is an auto-layout frame
  with item spacing. Direct.
- **Spacing tokens to variables.** Both sides are numbers on a named scale.
- **Type tokens to text styles or float variables.** Direct at 1920, because
  that is where the fluid scale is at its declared maximum.
- **Named states to variants.** `open` / `closed`, light / dark ground.
- **Component identity.** The `data-block` marker carries the Figma name, so
  the join is explicit rather than inferred from appearance.

## What does NOT translate cleanly, and why

- **Fluid type and spacing.** Oxford's scales are
  `calc(Xrem + Y * var(--fluid-bp))`, continuous between 320 and 1920. Figma
  variables are discrete. You can hold the 320 value and the 1920 value as two
  modes, but the curve between them is not representable. **Decide which end
  the Figma file describes and say so on the cover.** Oxford's boards are
  built at 1920.
- **`outline` and pseudo-elements.** Used heavily in the annotation layer
  precisely because they take no layout space. Figma has no equivalent that
  does not affect layout.
- **The six-mode matrix as authored.** Oxford's scopes nest: the page carries
  `data-theme`, and the header and footer regions carry their own. Figma modes
  do not nest; a nested scope has to become an explicitly-moded child frame.
- **Blend modes in the watermark.** The Oxford logo overlay needs
  `mix-blend-overlay` on the wrapper **and** `mix-blend-plus-lighter` on the
  image. Both matter, and Figma's blend model will not reproduce the pair
  faithfully.
- **Content-driven layout.** A grid row that reflows because a supervisor has
  two names is one frame in Figma and three different frames in reality.
  Figma gets the representative case; the canvas gets the real one.
- **Live DOM behaviour.** Accordion disclosure, filter state, pagination. The
  canvas has them because it is real HTML. Figma gets variants of the end
  states, never the transition.

## Direction of travel

On this project the canvas leads and Figma follows, because the canvas is
verifiable against the live site and the Figma file is two years stale. On a
Sitekit fork the opposite is true. **Decide which is upstream before starting,
and write it down,** because the answer determines who wins every subsequent
disagreement.
