# Component catalogue

17 records. **5 are new**; the rest are restyles or straight reuse of generic
slices. Component names and page coverage were extracted programmatically from
the `data-block` markers in the built boards, not recalled.

**No component has a Figma node id.** The Figma rebuild has not started. Every
`figmaNodeId` is deliberately `null` rather than guessed.

**A caveat worth reading.** Where this catalogue says a component is *not* new,
that is a judgement from its domain, not a reading of the Sitekit master's
component matrix. Verify before graduating anything.

---

## Chrome - reused, restyled to live

### Header region · `numiko:search-dropdown + numiko:menu-drilldown`
All five pages. Search and Menu sit together in **one** box, 226x46, with gold
icons and cream labels - measured off live at 1920 after a first attempt boxed
Search alone and left Menu outside.

### Breadcrumb · `numiko:breadcrumb`
Four pages. Sits **flush under the header as a strip of its own**, not inside
the hero's top padding: a negative top margin cancels that padding and a bottom
margin puts it back underneath. Carries exactly one keyline, on its underside;
the rule above it is the header's own bottom keyline.

### Footer · `numiko:footer`
Four pages. Generic.

### Section menu (Show contents) · *no component name*
Four pages. **Explicitly not a numiko component** - its block marker reads
`nav in block-numiko-mainpagecontent`, so it is a page-level arrangement. Full
width, 33px top and bottom, top keyline.

---

## Content - reused, restyled to live

### Hero · `numiko:hero`
All five pages. Themed ground via `var(--primary)` with the dark scope applied.
On the project page the hero also carries the entire structured field card,
which is where the project's most-iterated design decision landed.

### Rich text · `numiko:rich-text`
Three pages. 12-column split measured on live: heading in columns 1-4, prose in
5-12, on the page ground with **no panel around it**. Where several splits stack
in one section the gap lives on the stack, never on each row - otherwise the
last row's margin escapes the section and doubles the distance to the next one.

### Media / hero image · `numiko:media`
Course page. Generic.

### CTA promo · `numiko:cta`
Course and project pages. A photograph beside a teal panel carrying heading,
prose and a link. **One component for both pages** rather than two that drift -
it was extracted when the project page needed a real ending instead of a button
in an empty white card.

---

## Finder - likely a restyle of Sitekit's search-and-results family

Grouped because they work as one screen. All four are judged *not* new, but the
mapping to Sitekit's own search slice is unverified.

### Course search · `numiko:course-search`
### Filter results · `numiko:course-filters`
Four gold dropdowns plus applied-filter chips and a Clear filters control. The
**subject-area taxonomy behind it is still undefined** - see open threads.
### Result count · `numiko:course-results`
### Pagination · `numiko:pager`

---

## NEW - research-admissions specific

### Application deadlines · `numiko:deadlines` - **NEW**
Course page. A gold-ground panel listing the application deadlines, every row
ruled with `var(--keyline)` including the last. The last row originally had no
rule, which read as an unfinished table.

### Project key facts (field list) - **NEW**
Project pages. **The most-iterated element on the project**, and the one that
best shows the method working. Nine structured fields of the research-project
content type, in the hero card, three columns, one treatment throughout: gold
icon, label, value underneath.

It arrived there through four changes in one session, each from real feedback:

1. It was a *Key facts accordion* below the fold.
2. Back-end review: those are **fields on the content type**; putting them in
   accordion items means wiring each field into a slice or asking an editor to
   type them twice. It became a static field list.
3. The facts were then split across two places, hero and panel. Merged into one
   card in the hero.
4. Ten fields at one weight read as a wall. An attempt at two registers
   (prominent four, quiet six) was rejected as reading like two different kinds
   of thing. Settled on **one treatment, three columns** - and then on nine
   fields, because deadline and year of entry say one thing and live's own
   course page already writes them as one line.

### Project collection · `numiko:project-collection` - **NEW**
Collection page. A named collection of research projects as its own page type.

### Project result card · `numiko:project-result` - **NEW**
Finder. Carries status, funding and collection chips plus course, subject area
and deadline. The whole card is the link, not just the title.

---

## NEW - tooling

### Clickable-hotspot annotation layer - **NEW**
Prototype shell (`index.html`) only. Marks every link that actually navigates
with a magenta dashed outline plus a cursor badge on a magenta disc.

- **Magenta on purpose**: Oxford's palette contains no pink, so the marks can
  never be mistaken for part of the design.
- **Costs no layout**: drawn with `outline` and a `::after` pseudo-element, so
  switching it on moves nothing and adds nothing to the page's own markup.
- **Cannot swallow a click**: the badge sets `pointer-events: none`.
- **Switchable**: an icon button in the prototype chrome, carrying the same
  magenta so the switch and its effect read as one thing.
- **Prototype only**: the canvas boards are the design deliverable and stay
  unmarked.

Hotspots per page as built: course 1, finder 6, collection 17, project 3,
closed project 1. The course page having exactly one route onward - at the very
bottom - is a finding the layer surfaced rather than a bug in it.

**Strong candidate for the rollout skill**: any clickable prototype has this
problem.
