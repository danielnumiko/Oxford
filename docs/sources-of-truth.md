# Sources of truth — Figma · Confluence · Drupal

Sitekit is described across **three systems**, and they deliberately don't use
identical names. This doc is the map between them; the machine-readable version
is [`component-model.json`](component-model.json).

## The three sources

| Source | Holds | Authority |
|---|---|---|
| **Figma** (`Sitekit with Variables`, key `rI6VItwQ60fQCh11BshN11`) | Design — every component, variant, token | **Source of truth for anything visual.** When design and spec disagree, Figma wins. |
| **Confluence** (space `SITEKIT`, id `13467650`) | Written spec — functionality, variants, CMS fields | Source of truth for behaviour/fields, **not** brand/styling. |
| **Drupal** | The build (install profile) | Determines **build status** and machine names. |

- Figma node URLs use a **dash** (`1844-28444`); the Plugin API uses a **colon**
  (`1844:28444`). URL pattern:
  `figma.com/design/rI6VItwQ60fQCh11BshN11/Sitekit-with-Variables?node-id=<node>`
- Confluence page URL: `numiko.atlassian.net/wiki/spaces/SITEKIT/pages/<pageId>`.
  Master index = **Component library matrix** (pageId `1893302365`; columns
  Component | Built | Spec | Figma | Notes). Every spec page follows the section
  order: **Overview · Figma design · CMS fields · Behaviour · Variants and
  options · Notes**.
- **Status**: `built` = in the Drupal install profile; `not-built` = designed
  only, lives in the matrix Pipeline section.

## How one component maps across all three

Look it up by any name; resolve to the others via `component-model.json`. Example:

| Figma | Confluence | Drupal | Figma node | Confluence page | Status |
|---|---|---|---|---|---|
| `People slice` | `Person teaser` | *(tbc)* | `1844-28708` | `1893237083` | built |
| `Rich text slice` | `Rich text` | `slice_content` | `1844-28444` | `1893466495` | built |
| `Media carousel slice` | `Gallery` | *(tbc)* | `1844-28640` | `1893564684` | built |

## Name reconciliations (never assume they match)

- Figma `Rich Text` → Confluence `Rich text` → Drupal `Content` (`slice_content`)
- Figma `People slice` → Confluence `Person teaser`
- Figma `Media carousel slice` → Confluence `Gallery`
- Figma `Search and results slice` → Confluence `Search results`
- Figma `Navigation` → Confluence `Nav Bar` (was "Header and menus")
- Teaser family: Figma `X slice` (Events / People / List slice) → Confluence `X teaser`
- Figma pages `News` / `Blogs` / `Events` → `News Article` / `Blog` / `Event`
- Confirmed Drupal machine names so far: `slice_content` (Rich text),
  `slice_testimonial` (Quote/Testimonial), `slice_teaser_text_only` (Text only
  teaser), `homepage` (Homepage content type). Others `null` until confirmed —
  not guessed.

## Not built (Pipeline)

In This Section · Jump links · Icon · Teaser carousel · Text only teaser ·
News feed · List teaser · Contact slice · Contact list · **Map slice** (spec stub
only, no Figma design yet). Everything else in `component-model.json` is built.

## Known gaps

- **Figma pages missing their Confluence spec widget:** Event, Person, Related
  content, Text only teaser. (Widget URLs live in private plugin data and can't
  be set via the API — the widget must be pasted onto the Figma page manually.)
- Drupal machine names are only partially confirmed (see above).

## A note on node IDs

`component-model.json` records the **master's** Figma node IDs. A Figma *file
duplicate* preserves node IDs, so these generally still resolve in a fork — but
because components get rebuilt over time, **resolve by page/component name first**
and treat the node ID as a convenience anchor, not a guarantee.

## Keeping this accurate

Verified 2026-08-05 against the live Figma file and Confluence. Re-verify node
IDs via the Plugin API (`getNodeByIdAsync`) and Confluence pages via the
Atlassian MCP after structural changes. The Atlassian connector can be flaky —
always confirm a fetched page's id/title before trusting it.
