# Decisions and turning points

Chronological. Dates are given where they are recorded; later entries are from
the current working session (14 December 2026) and are ordered, not dated.

## 4 December 2026 - Build the current state, not a proposal

**Decision.** Reproduce the live undergraduate admissions journey faithfully
rather than design an improvement.

**Reasoning.** The brief is about navigation failure. Two failures are visible
in the live build and are the whole point: the mega-menu stops at level 3, so a
level-5 page has no menu representation while its breadcrumb runs to five; and
level 5 has no "Pages in this section" nav at all, so sibling navigation
disappears entirely at depth. Showing the client the failure in situ is more
persuasive than describing it.

**Changed.** Accuracy against live became the governing value. Nothing is
"fixed" on these pages unless asked.

## 4 December 2026 - Build at 1920, in stacked artboards

**Decision.** Author every board at a 1920 viewport, and split long pages
across two stacked artboards.

**Reasoning.** Two independent findings. First, Oxford's type and spacing are
fluid between 320 and 1920, so only at 1920 does every value equal the scale's
declared maximum; everywhere else the numbers are fractions and cannot be
checked. Confirmed three ways against cap heights and container padding.
Second, the canvas renders at most ~8,000px of any artboard, and a full page at
1920 runs 8,000-13,500px.

**Changed.** Every measurement since is taken at 1920. Page boards became
`X.dc.html` plus `X-2.dc.html`, each a window onto the same content.

## 11 December 2026 - The live CSS is the token source, not screenshots

**Decision.** Read Oxford's colours out of the aggregated theme CSS. Never
sample them from an image.

**Reasoning.** Three values recorded from screenshots were wrong by one or two
digits: `#25D2FF` for `#26D2FF`, `#DFEDF9` for `#E0EDF9`, `#F2D25F` for
`#F2D25E`. A fourth, a `#00B6E8` hover, had been invented outright.

**Changed.** The invented hover was removed from all boards. A verified token
file was written. **This canvas became the Oxford source of truth**, with the
explicit rule that anything invented in it propagates into future work.

## 11 December 2026 - Bind colour to primitives, not semantics

**Decision.** Bind arbitrary values to the primitive ramps; reserve semantic
names for genuine roles.

**Reasoning.** A semantic name means a different colour in each of six scopes.
Choosing one for an arbitrary inline style asserts a role that may be wrong
elsewhere. A primitive asserts only the colour.

**Changed.** Reached 95% of colour, 92% of type and 99% of spacing bound to
names Oxford itself declares.

## 11 December 2026 - Every change lands in both artifacts

**Decision.** The canvas and the clickable prototype are updated together,
every time, without being asked.

**Reasoning.** They are two artifacts off one source and serve different
purposes - the canvas to see five pages at once, the prototype to walk the
journey at real size. Updating one silently staled the other.

**Changed.** `gar_pipeline.py` now cuts the prototype from the **bound** boards
and asserts the two match before anything is published.

## Give the hairline rule a name - `--keyline` (NEW)

**Decision.** Declare one token for the hairline rule, in each scope.

**Reasoning.** Live draws rules with `#61615F` on light grounds and white at
10% on dark, and names neither in its token layer. With no name, the boards had
invented three different treatments - a hardcoded `#C9C9CE`, `--body` at full
strength, and `--body` at 30% opacity - each plausible, none correct.

**Changed.** Every rule now reads `var(--keyline)`. This is the clearest
example on the project of a missing *name* causing a real defect, and the
strongest candidate for graduation into the Sitekit master.

## Put the spacing on live's own step, and audit that it stays there

**Decision.** Set the page constants to live's scale (66 / 88 rather than
60 / 93) and add a build-failing spacing audit.

**Reasoning.** A hand-typed number looks plausible on the page and quietly
misses the scale. One had already caused a visible bug: the binder snapped a
`padding: 60px` to 66 but left the matching `margin: -60px` raw, leaving six
pixels of stray hero padding above the breadcrumb.

**Changed.** `space_audit.py` joined the pipeline and fails the build on any
off-scale value. Currently: 0 off-scale.

## Structured fields are not accordion items

**Decision.** Replace the Key facts accordion with a static field list.

**Reasoning.** GAR's back-end developer flagged that reference ID, subject area
and project collection are **fields on the content type**, so pulling them into
accordion items means either wiring each field into a slice or asking an editor
to type the information twice - work for no reader benefit.

On inspection the argument covered **six of the seven** items, not the three
named: the course offering, places available and mode of study are fields too.
Only the longer funding wording was genuinely prose, so it moved into the body
with the rest of the writing.

**Changed.** The project page now has **no accordion at all**. A back-end
constraint produced a better page, which is worth noticing.

## One card, one treatment

**Decision.** Every structured field in a single card in the hero, three
columns, identical treatment: gold icon, label, value underneath.

**Reasoning.** Three successive readings, each from real feedback:
*the facts are in two places* → merge them; *ten fields at one weight is
overwhelming* → first attempt gave the card two registers; *that reads as two
different kinds of thing* → they are all the same kind of thing, so one
treatment. Three columns rather than four because four packs the labels tight
enough to read as a table; three gives each field about 545px, which suits a
two-line value and a long label.

**Changed.** The intermediate two-register version was built, shipped, shown
and then withdrawn within the same session. Worth recording that the rejected
step was the one that produced the right answer.

## Merge the deadline and the year of entry

**Decision.** One field, labelled "Application deadline for 2027-28 entry".

**Reasoning.** They were two fields saying one thing: when you apply, and what
you would start. Live's own course page already writes them as a single line,
so the merge follows live rather than inventing copy. Nine fields then fill
three columns exactly.

**Changed.** Three even rows with nothing left over. Three further merge
candidates were examined and **deliberately not forced** - see
`open-threads.md`.

## Mark what is clickable, in a colour the brand does not own

**Decision.** Add a magenta hotspot annotation layer to the prototype only.

**Reasoning.** Nothing on a faithful reproduction tells a reviewer where the
journey goes, so they hunt. An indicator has to be unmistakably *not* the
design, which rules out every colour Oxford uses.

**Changed.** Two iterations after the first: the toggle became an icon button,
and the mark moved from a border alone to a cursor badge on the hotspot,
because a dashed border is easy to read past on something the size of a
breadcrumb link. The canvas boards stay unmarked - they are the design.
