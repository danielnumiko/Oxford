# Gotchas: failures, dead ends and tool limits

## Reading the live site

**ox.ac.uk returns 403 to `curl` and to headless Chrome.** Headless gets a
"Performing security verification" page, not the asset. Read live pages and
assets through the browser pane instead. A saved copy of anything needed
repeatedly belongs in the repo.

**Set the viewport before measuring, and set it again next turn.** The browser
pane's emulated size resets between turns. A measurement taken at the default
size on a fluid-scale site is a fraction of two endpoints and is not
reproducible.

**`location.reload()` inside an injected script cuts the script off.** The page
navigates while the script is running and the result never returns. Do the
navigate/resize in one call and the measurement in a separate one.

**Selectors match the wrong element more often than you expect.** A query for a
`span` containing "Graduate" matched the breadcrumb link rather than the hero
chip and produced nonsense offsets; a query for "DPhil in Biology" matched the
breadcrumb rather than the `h1`. Constrain by something structural - a border
width, a parent - and sanity-check the numbers before trusting them.

**Colour sampled from a screenshot is wrong.** Three values on this project
were out by one or two digits. Screenshots carry colour-managed, compressed
pixels; stylesheets carry intent.

**A grep for `--` spacing properties returns nothing on this site, and that is
misleading.** Oxford's spacing is tokenised as utility classes, not custom
properties. Read it from the `.mt-fl-*` / `.py-fl-*` rules.

## The Claude Design canvas

**An artboard taller than ~8,000px is silently cut off.** Not at any zoom, not
fixable by setting a taller frame in `canvas.json`. Verified across five boards
where the visible fraction matched `8000 / frame_height` every time - which is
what distinguishes a render cap from a font or content problem. Split long
pages into stacked artboards.

**An image `src` that is an interpolated hole renders broken.** `src="img/{{item.img}}"`
inside an `<sc-for>` 404s, even though a `{{item.title}}` text hole in the same
card resolves fine. Flatten loops to static HTML with literal `src` values
before publishing.

**A local preview does not reproduce that bug.** Without the dc runtime the
loop template never expands, so a broken-image count comes back clean. The only
reliable check is to open the published artifact and look.

**Crop frames are deliberate.** The page-reproduction boards wrap content in a
fixed-height `overflow:hidden` div - a window onto a much longer page. Never
re-fit those frames to content height.

## The prototype shell

**An iframe gets an opaque origin.** The shell then cannot see which page is
showing and Back can never light up. Pages are rendered into a **shadow root**
instead, which keeps the page's CSS off the chrome while leaving everything in
one document.

**Custom properties declared on `:root` match nothing inside a shadow root.**
Rewrite `:root` to `:host` when lifting the stylesheet in.

**`@font-face` is ignored inside a shadow root.** The rules have to be lifted
into the document head, where they are honoured.

**`window.history` is read-only**; assigning over it makes every push throw.
The shell keeps its own `trail` array.

## Build and tooling

**Never run a single build script.** `gar_build.py` alone leaves raw literals
in the boards; `proto_build.py` alone cuts a prototype from unbound boards.
Only `gar_pipeline.py` does the whole sequence and then checks it.

**A partial binding pass is worse than none.** The binder snapped
`padding: 60px` to the 66 token but left the matching `margin: -60px` raw,
leaving six stray pixels that showed up as a visible gap. If a value is going
to be bound, every use of it has to be.

**A bottom margin on the last child escapes its section.** The section's inner
container had no vertical padding, so the margin collapsed out and added to the
section's own 66, giving gaps of 198 where live gives 132. Put the gap on the
stack (`display:flex; gap:`), not on each row.

**Python raw strings and injected JavaScript do not mix predictably.** A
`.join('\n')` written into a generated script came out as a literal line break
and broke the script silently - the page simply never loaded, with no console
error. Join CSS on a space and avoid the escape entirely.

**`git add -A` stages things you did not mean.** Two unrelated untracked paths
got staged this way. Stage the directory you changed.

## Tool limits worth knowing

- **No ImageMagick on this machine.** `sips` handles crop and resize;
  contact sheets can be built as an HTML grid rendered headless.
- **`sips` crop offsets are unreliable.** Render at the size you want rather
  than cropping to it where you can.
- **`publish_files` refuses paths outside the working folder.** Stage into a
  folder inside the project, publish, then remove it.
- **`gh` is not installed here**, so GitHub Pages build status cannot be read
  from the CLI. Poll the deployed URL for a marker string instead.
- **GitHub Pages lags a push by 20-60 seconds.** A page that looks stale
  immediately after a push usually is not: it is mid-deploy. This caused
  repeated "has this been pushed?" exchanges. Verify by fetching the deployed
  file and grepping for a marker, not by eye.

## Process

**Automated checks pass pages that look wrong.** Every bug a reviewer actually
noticed on this project - a breadcrumb colliding with a chip, a missing rule on
the last row of a table, a card that wanted four columns - passed the type,
spacing, sync and journey audits cleanly. **Render the page and look at it.**

**Build the rejected option anyway.** The two-register facts card was built,
shipped and withdrawn within one session, and the rejection is what produced
the right answer. Showing two renders settles a visual argument in one round
rather than three.
