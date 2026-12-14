# Open threads

Live and unfinished as at 14 December 2026. Nothing here is closed.

## The big one: Figma has not been rebuilt

The Oxford Figma file (`QBcZ7PsJmz59ygy7HREVaX`) is roughly two years old and
was never tokenised to the standard now in use. It currently holds **design
reference only** - specifically node `16975:19045`, a frame of five full-page
screenshots of the live journey (verified 14 December 2026).

**No GAR component has a Figma node.** The plan is to rebuild the file with
proper variables and modes, aligned with Sitekit and with the sibling forks.
`method/artifact-to-figma.md` holds the mapping and the known translation
limits. This is the single largest piece of outstanding work.

**Decide and record which direction is upstream before starting.** On this
project the canvas leads because it is verifiable against the live site. That
is the opposite of a Sitekit fork, and the answer settles every later
disagreement.

## Unconfirmed in the token mapping

**The three Core colour mappings are a proposal, not a reading.** Oxford's
`--primary` is a ground and `--accent` is the brand colour, which is why they
are matched to `Core/Default` and `Core/Foreground strong`. **Confirm before
building into Figma**, because every component binding inherits the choice.

The mapping was read out of Still Water (`mYwZcEQDxd1UzJBfNLATgf`) because
Winchester has no file key on record. The two should agree, being forks of the
same base, but that has not been checked.

## Questions flagged to GAR and not yet answered

1. **Reference ID format.** Is it auto-generated, department-entered, or both?
   The design shows `BIOL-2027-0012` as a placeholder.
2. **Subject-area taxonomy.** Undefined. The finder's filter depends on it, and
   so does whether subject area should appear on the project page at all -
   on the current example it duplicates the course title ("DPhil in Biology" /
   "Biology").
3. **Which course the apply button targets** when a project is offered by more
   than one. Undesigned.
4. **The disabled apply button's contrast ratio is 1.57:1.** Below any
   accessible threshold. Needs a decision, not a workaround.
5. **UNIQplus** (brief section 6) is not designed.

## Design questions raised and awaiting an answer

- **The deadline appears four times on the project page** - in the field card,
  beside the Apply button, and twice inside How to apply. Two of those are real
  copy that cannot be edited. The card and the Apply button sitting ~40px apart
  repeating the same date is worth resolving.
- **Three merge candidates examined and deliberately not forced.** Course
  offering + subject area (would break the finder's filter); funding + project
  collection (one is a filter status, the other a navigational link); mode of
  study + expected length (already merged, and the precedent for the deadline
  merge). Recorded so nobody re-opens them cold.
- **The collection page still has an accordion.** If any of its items are
  fields rather than prose, the same treatment that fixed the project page
  should apply. Awaiting the back-end view.
- **One deliberate departure from live, unresolved.** The course page has extra
  space between the hero image and the anchor menu, added on request; live has
  none. The audit flags it every run rather than normalising it. Whether to
  close it up has not been answered.

## Known, accepted inaccuracies

- **193 colours and 214 font sizes match nothing live**, concentrated in the 18
  hero-option exploration boards - including `#6B7280`, Tailwind's grey, which
  is not an Oxford colour.
- **The saved homepage footer renders 1121px tall against 1016 on live.**
- **The saved boards read "Visitors/tourists" where live capitalises the T.**
- Two card-internal rhythm differences on the course page, +6px and -5px,
  caused by `align-items:center` with the taller Apply button. Accepted as
  within tolerance.

## Repo state

- Working branch `oxford-prototypes`, pushed to the `oxford` remote
  (`danielnumiko/Oxford`) as `main`. **Not merged into local `main`.**
- `origin` points at Sitekit-starter and is untouched by this work.
- Two untracked paths offered for commit and not yet answered:
  `prototypes/ai-search-wireframe.html` and `prototypes/oxford-photos/`.
- **Only 18 of the 54+ canvas boards have build scripts.** The rest exist as
  HTML only and must be hand-edited. Read `prototypes/oxford/README.md` before
  touching a board.

## Candidates for graduation into Sitekit or the rollout skill

Not yet proposed to anyone - listed here so the cross-project synthesis can
consider them:

1. **`--keyline`** as a named token in the master.
2. **The hotspot annotation layer**, which any clickable prototype needs.
3. **The audit trio** - type fingerprint, geometry diff, spacing audit - as
   reusable tooling for any "match the live site" project.
4. **The dual-artifact pipeline** with its cross-artifact sync assertion.
5. **The "structured fields are not accordion items" rule**, which came from a
   back-end constraint and improved the design.
