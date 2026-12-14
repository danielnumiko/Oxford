# Authoritative coordinates

All verified on **14 December 2026** unless marked otherwise.

## Artifacts

| What | Slug | URL |
|---|---|---|
| **Design canvas** - Oxford UG admissions journey, current state | `e80c84f3-9c87-481f-a229-e135dde52874` | https://claude.ai/artifact/VexMw6iqCyYbWhtUCg1gBd |
| **Clickable prototype** - 1920x1080, Oxford research projects | `97392586-9014-4854-93f9-e8681a7a88b1` | https://claude.ai/artifact/Kg5Hoqn6qUeazD6GnJeGwa |

The canvas is made from the **Claude Design artifact type**, so its page comes
from the type; only the files under `project/` are the project's own.

### Canvas files (verified by `list_files`)

- **GAR pages (5):** `project/gar-course.dc.html`, `gar-finder.dc.html`,
  `gar-collection.dc.html`, `gar-project.dc.html`, `gar-project-closed.dc.html`
- **Journey pages (9):** `project/Main.dc.html` + `Main-2`,
  `UndergraduateAdmissions` + `-2`, `Applying` + `-2`,
  `GuideForApplicants`, `UCASApplication` + `-2`
- **Working duplicates (9):** `project/work-*.dc.html`
- **Hero options (18):** `project/opt-{a,b,c,d,e,f,g,h,k}.dc.html` and `-open`
- **Pattern boards (16):** `project/pat-*.dc.html`
- **Layout:** `project/canvas.json`
- **Assets:** `project/img/` (~90 images), `project/fonts/TiemposHeadline-Light.otf`,
  `project/logo-overlay.svg`

**57 `.dc.html` boards in total.**

### Prototype files (verified by `list_files`)

`index.html` (the shell), `gar-course.html`, `gar-finder.html`,
`gar-collection.html`, `gar-project.html`, `gar-project-closed.html`,
`img/` (4 files), `logo-overlay.svg`, `fonts/TiemposHeadline-Light.otf`.

## Public mirror

https://danielnumiko.github.io/Oxford/prototypes/oxford/prototype/

Public repository, GitHub Pages. Rebuilds 20-60 seconds after a push.

## Figma

| What | Key | Note |
|---|---|---|
| **Oxford production designs** | `QBcZ7PsJmz59ygy7HREVaX` | Node `16975:19045` **verified 14 Dec 2026**: a frame holding five full-page screenshots of the live journey, 1280 wide, heights 7721 / 9673 / 8652 / 5422 / 6800. Design reference only. ~2 years old, never tokenised. |
| **Sitekit neutral master** | `rI6VItwQ60fQCh11BshN11` | "Sitekit with Variables". Oxford is **not** a fork of it. |
| **Still Water (sibling fork)** | `mYwZcEQDxd1UzJBfNLATgf` | The token mapping in `method/artifact-to-figma.md` was read out of this file on 11 Dec 2026. |
| **Aston (sibling fork)** | `O1c99QziJ5X9nwyXQmZK6C` | Not used by this project. |

**No GAR component has a Figma node id.** The rebuild has not started.

## Live site - the actual source of truth

- Project page: `ox.ac.uk/admissions/graduate/courses/research-projects/Virome-metagenomics-from-clinical-samples`
- Collection page: `/admissions/graduate/courses/research-projects/ellison-institute-of-technology`
- Listing: `/admissions/graduate/courses/research-projects`
- Undergraduate journey: `/`, `/admissions/undergraduate`, `/admissions/undergraduate/applying-to-oxford`, `…/guide-for-applicants`, `…/ucas-application`

**Read through the browser pane.** `curl` and headless Chrome both get 403.

Token layer: the two `sites/default/files/css/css_*.css` aggregates carry the
theme. `themes/custom/numiko/dist/main-site-*.css` is only a lightbox.

Logo overlay watermark:
`/themes/custom/numiko/dist/logo-overlay-BJ4D6gBI.svg` - fixed, `left:33.333%`,
1280x1529, `opacity:.33`, wrapper `mix-blend-overlay`, image
`mix-blend-plus-lighter`, `z-index:-10`. **Both blend modes matter.** A saved
copy is in `prototypes/oxford/live/`.

## Working files

`/Users/danielwilson/Sitekit design system/prototypes/oxford/`

```
build/      ~30 Python scripts; gar_pipeline.py is the entry point
boards/     the built .dc.html boards, plus img/ and fonts/
prototype/  the built static site
tokens/     ox_tokens.json, ox_primitives.json, sitekit_mapping.md
live/       saved live assets
audit/      captured live fingerprints
```

Git: branch `oxford-prototypes`, remote `oxford` → `github.com/danielnumiko/Oxford`
(pushed as `main`). `origin` → Sitekit-starter, untouched.

**Read `prototypes/oxford/README.md` before changing any board**: only 18 of the
boards have build scripts; the rest are hand-maintained HTML.

## Confluence / Drupal

- Sitekit space **SITEKIT**, spaceId `13467650`; component matrix pageId
  `1893302365`. *(From project records, not re-verified in this snapshot.)*
- **No GAR component has been matched to a Confluence page**, so
  `component-model.json` omits the field rather than guessing.
- **No Drupal install has been inspected** for this project. The `numiko:*`
  names in `component-model.json` are the markers carried in the boards, not
  names read from a Drupal install.
