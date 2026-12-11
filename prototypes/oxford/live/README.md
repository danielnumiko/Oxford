# Live Oxford pages behind the GAR boards

The research project content type already exists on ox.ac.uk. These are the
pages the boards reproduce, measured at a 1920 viewport on 11 December 2026.

| page | url |
|---|---|
| project page | /admissions/graduate/courses/research-projects/Virome-metagenomics-from-clinical-samples |
| collection page | /admissions/graduate/courses/research-projects/ellison-institute-of-technology |
| listing / finder | /admissions/graduate/courses/research-projects |

## Measured geometry

Three `section.c-separator` blocks, each padded 66 top and bottom:
Key facts, Project description, How to apply.

- **Key facts is a panel**: white, `rounded-fl-lg`, with a 10px gold left edge
  drawn as `linear-gradient(to right, #F2D25E 10px, #FFF 10px)`. On live it is
  an accordion, one row per fact, with an Expand all control.
- **Project description and How to apply are not panels.** They sit on the page
  ground in a 12-column split: heading in columns 1-4 (left 66, width 567),
  prose in columns 5-12 (left 677, width 1177), 44 gap, 66 gutter.
  The heading is static, not sticky.
- **Logo overlay**: `/themes/custom/numiko/dist/logo-overlay-BJ4D6gBI.svg`,
  855x1021 intrinsic, rendered 1280x1529. Wrapper is `position:fixed`,
  `left:33.333%`, `top:0`, `translateY(-5%)`, `opacity:.33`,
  `mix-blend-mode:overlay`, `z-index:-10`; the image inside carries
  `mix-blend-mode:plus-lighter`. The boards use the same asset and the same
  two blend modes, positioned absolute within the section because a board is
  one long static page rather than a scrolling viewport.

The asset cannot be fetched with curl: the origin returns 403 to it. It was
read through a real browser session and is kept here as logo-overlay.svg.
