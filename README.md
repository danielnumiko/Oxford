# Sitekit design system

The client-neutral reference for **Sitekit**, Numiko's foundational Figma design
system. The Figma file `Sitekit with Variables` (`rI6VItwQ60fQCh11BshN11`) is the
**neutral master**: a fully tokenised, brand-free wireframe that every client
project **duplicates and re-themes** via variables and front-end styling, while
keeping each component's underlying function intact.

This repo documents that master accurately and explains how to re-skin a fork
from a visual reference (concept design, live site, or prototype).

> Client projects (forks) live in their own files/repos. Nothing
> client-specific belongs here.

## Philosophy — a starting point, not a template

Sitekit is a **starting point**, deliberately **not cookie-cutter**. Clients need
to stand out in their sector — and that comes from their brand *and* from creative
front-end work on top of the system. Two rules hold it together:

- **Functional fidelity — the back-end is fixed.** A component's functionality,
  behaviour, CMS fields and variants stay true to spec, so the Drupal build is
  unaffected. Never change *what a component is*, or add functionality it doesn't
  have.
- **Front-end freedom — the styling is yours.** Beyond the tokens, restyle freely
  to match the brand or concept: layout, padding, composition, boxes, borders,
  dividers, image treatment. This is encouraged, not a deviation.

The craft is to **push the front-end as far as it will go to look distinctive —
right up to the line where function would change** (and start impacting Drupal
config). That line is concrete: a component's functional contract is the
**CMS fields** and **Behaviour** sections of its Confluence spec (see
[docs/sources-of-truth.md](docs/sources-of-truth.md)). Anything in those sections
needs back-end consideration before changing; everything else — layout, spacing,
colour, type, borders, decoration — is front-end, and free.

## TL;DR

1. **2 colour modes**: `Light`, `Dark`. Set on the outermost frame; children inherit.
2. **4 breakpoints**: `320`, `768`, `1280`, `1920`. Set on the outermost frame.
3. **4 collections**: `Breakpoint`, `Typography`, `Tailwind colours (Primitive
   tokens)`, `Colours (semantic)`.
4. **Brand pivot is `Accent (brand)`** — the only token that may point at a brand
   primitive. The neutral master ships **no brand primitives**; a fork adds its
   own and re-points this one alias.
5. **Everything is fluid** — bind sizes to `Breakpoint` tokens and colours to
   `Colours (semantic)`. Never hardcode, never bind to primitives.
6. **State naming**: `Default` / `Hover` / `Pressed` / `Disabled` / `Selected`.

## Start here

- **[docs/architecture.md](docs/architecture.md)** — the two-axis mental model, the four collections, file structure, conventions.
- **[docs/usage.md](docs/usage.md)** — the re-theming workflow, token-choice guide, building new components.

## Reference docs

| Doc | Covers |
|---|---|
| [docs/colours.md](docs/colours.md) | Primitive + semantic colour, Light/Dark, the `Accent (brand)` pivot |
| [docs/spacing.md](docs/spacing.md) | Spacing scale, grid, column-layout tokens, radii, borders, image sizes |
| [docs/typography.md](docs/typography.md) | Font families/weights, fluid size scale, text styles |
| [docs/components.md](docs/components.md) | Full catalogue — Foundations, Content types, Blocks, Slices |
| [docs/sources-of-truth.md](docs/sources-of-truth.md) | How each component maps across Figma / Confluence / Drupal; name reconciliations; build status |
| [docs/component-model.json](docs/component-model.json) | Machine-readable component model (Figma node, Confluence pageId, Drupal name, status) |
| [docs/tokens.json](docs/tokens.json) | Machine-readable dump of every variable, all modes |
| [docs/imagery.md](docs/imagery.md) | Fallback image population — royalty-free (Pexels via `PEXELS_API_KEY`), placing images into Figma |

> **Secrets:** never commit API keys. `tools/pexels-fetch.py` reads `PEXELS_API_KEY` from the environment — copy `.env.example` → `.env` (git-ignored) and set it there.

## Principles

1. **Neutral by default** — no brand ships in the master; a fork adds it.
2. **Function fixed, front-end free** — keep each component's function, CMS fields and behaviour true to spec (the back-end depends on it); restyle layout, composition and styling freely. See Philosophy above.
3. **Everything fluid** — sizes resolve per breakpoint (320/768/1280/1920), colours per mode (Light/Dark).
4. **Client-specific content lives in forks**, not here.

## Inspecting the file live

Use the Figma Plugin API via MCP (`use_figma` for reads; fileKey-based Dev Mode
tools reach individual nodes). Note: `get_metadata`'s page listing is
unreliable — use the Plugin API (`figma.root.children`, `getLocalVariables*`) for
a complete picture. Skip the `Misc` / `Playground` / `Archive` Figma pages when
auditing — they're scratch space.

```js
const cols = await figma.variables.getLocalVariableCollectionsAsync();
const vars = await figma.variables.getLocalVariablesAsync(); // all types
node.setExplicitVariableModeForCollection(collection, modeId); // set a mode
```

## Keeping the repo accurate

After changing variables in the master, regenerate `docs/tokens.json` from the
Figma Plugin API (snippet in [docs/usage.md](docs/usage.md)); after structural
changes, re-verify `docs/component-model.json` (Figma `getNodeByIdAsync`,
Confluence via the Atlassian MCP). Update affected doc tables so the repo stays a
faithful mirror of the file.
