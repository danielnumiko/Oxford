# House rules settled on this project

## Sources and truth

1. **The live site is the source of truth.** Nothing goes on a board that was
   not read off ox.ac.uk or supplied directly. Anything invented propagates,
   because this canvas seeds future work.
2. **Copy cannot be invented.** Every word is lifted verbatim from a live page
   or from supplied material. Where a label had to be composed, it is composed
   out of live's own phrasing - for example merging two fields into
   "Application deadline for 2027-28 entry" because live's course page already
   writes "Upcoming application deadline for 2027-28 entry".
3. **Colour comes from the stylesheet, never a screenshot.** See
   `evolution/gotchas.md` for the three values this caught.
4. **Measure at 1920.** Both scales are fluid; 1920 is the only viewport where
   every value equals the scale's declared maximum.

## Token usage

5. **Bind to primitives for arbitrary values, semantics for roles.** A semantic
   name means a different colour per theme scope, so choosing one for an
   arbitrary inline style asserts a role that may be wrong. `--oxford-blue-950`
   is a safe statement; `--accent` is a claim.
6. **One name per concept, declared once per scope.** The `--keyline` token
   exists because rules were being drawn three different ways - a hardcoded
   hex in the sheet, `--body` at full strength, and `--body` at 30% opacity.
   One name, two declarations (light and dark), every rule says
   `var(--keyline)`.
7. **Leave it unbound rather than invent a value.** Where Sitekit has a token
   Oxford does not (`Core/Foreground muted`, `Button/Secondary/*`), nothing is
   made up to fill the gap. The gap is recorded instead.
8. **A value off the fluid scale is not automatically wrong.** Component-level
   padding uses the static scale. Check both before calling something a bug.

## Naming and the component contract

9. **Every block carries `data-block="Human name|numiko:component-name"`.**
   The human name is for the canvas; the `numiko:` name is the join key to
   Figma and Drupal. A block with no `numiko:` name is explicitly a page-level
   arrangement rather than a component, and says so.
10. **Component functions are named for what they are, not where they sit.**
    `promo()` closes both the course page and the project page, so it is one
    function rather than two that drift.

## Logic and state

11. **States are data, not duplicated markup.** `open_=False` is a parameter,
    not a second board - except where a whole-page state needs to be seen at
    once, which is why `gar-project-closed` exists as its own board.
12. **Structured fields are not accordion items.** Settled after back-end
    review: a field on the content type renders as a field. Pulling it into an
    accordion slice means either wiring each field into a slice or asking an
    editor to type it twice. Prose goes in slices; fields go in a field list.
13. **If it is the same kind of thing, it gets the same treatment.** Splitting
    one set of fields into a prominent group and a quiet group read as two
    different kinds of thing and invited the question of why a given field was
    in one and not the other.

## Build discipline

14. **The source is the master.** A board hand-edited in the canvas is
    overwritten on the next build.
15. **Run the pipeline, never a single script.** `proto_build.py` alone cuts a
    prototype from unbound boards; `gar_build.py` alone leaves raw literals in.
16. **Every change lands in both artifacts, every time, unasked.**
17. **Push after every change.** The repo, both artifacts and the public mirror
    are never allowed to drift apart. Allow 20-60 seconds for the Pages
    rebuild before judging the public mirror stale.
18. **Deliberate departures from live are recorded in writing.** There is
    exactly one on the course page: extra space between the hero image and the
    anchor menu, added on request. It is flagged every time the audit runs
    rather than quietly normalised.

## Communication

19. **Replies stay short and non-technical.** The reader is a designer, not a
    back-end developer.
20. **Say what was checked and what it returned.** "The type audit reports no
    differences across 46 shared runs" beats "looks right".
