# The working method, end to end

Numbered so it can be repeated on a new project without the originating chat.

## The surfaces, and what each is for

| Surface | What it is | What it is for |
|---|---|---|
| **Live site** | ox.ac.uk, read through the browser pane | The source of truth for every value and every word |
| **Python source** | `prototypes/oxford/build/*.py` | Where components and pages are actually authored |
| **Canvas artifact** | Claude Design, `.dc.html` boards | Seeing all pages at once; the design deliverable |
| **Prototype artifact** | 1920x1080 shell + pages in a shadow root | Walking the journey at real size; the clickable deliverable |
| **GitHub Pages mirror** | Static copy of the prototype | Sharing with people who have no artifact access |
| **Figma** | `QBcZ7PsJmz59ygy7HREVaX` | Design reference only today. The rebuild is an open thread |

## The steps

### 1. Brief in

Take the brief, and separately take the **live pages the brief is about**. On
this project the research-project content type was already live, so the work
was never greenfield - treating it as greenfield would have invented a
structure that already existed.

Write down what the brief leaves undecided. Those become flagged questions
carried through the whole project, not assumptions resolved silently.

### 2. Read the live token layer, never a screenshot

Open the live site in the browser pane. Fetch every `link[rel=stylesheet]`,
find the rules that declare the semantic custom properties, and parse them.

This is a hard rule with a scar behind it: three colours on this project were
sampled off screenshots and all three were wrong by one or two digits
(`#25D2FF` for `#26D2FF`, `#DFEDF9` for `#E0EDF9`, `#F2D25F` for `#F2D25E`).
Screenshots carry colour-managed, compressed pixels. Stylesheets carry the
author's intent.

Record the result as JSON in `tokens/`, with the date and the URL it came from.

### 3. Measure live geometry at the viewport you will design at

Oxford's type and spacing are both **fluid**, interpolating between a minimum
at a 320 viewport and a maximum at 1920. Measured anywhere between, every
number is a fraction. Measured at exactly 1920, every number is the scale's
declared maximum and therefore exact.

So: set the browser pane to 1920 wide, then measure. Record section padding,
container gutter, grid gap, and the type ladder. On this project that gave
66 top and bottom on every content section, a 66 container gutter, a 44 grid
gap, and a type ladder of 14.08 / 17.6 / 22 / 27.5 / 34.38 / 42.97 / 53.71 /
67.14.

### 4. Author components in Python, not in HTML

Each component is a function returning a string of HTML. A page is a
composition of those functions. This matters because:

- a component used on four pages is fixed once;
- a component carries its own `data-block="Human name|numiko:component-name"`
  marker, which is the join to the Figma and Drupal component of the same
  name;
- every value in it can be a named constant, so the spacing scale is enforced
  by the language rather than by discipline.

### 5. Build through the pipeline, never a single script

One command rebuilds everything:

```
python3 -I build/gar_pipeline.py
```

It runs, in order:

1. `gar_build.py` - emit raw boards from source into the canvas folder
2. `snap_spacing.py` - rewrite spacing literals to the live fluid/static scales
3. `align_rest.py` - rewrite colour, type and radius literals to live names
4. radius binding - any `border-radius: Npx` becomes `var(--radius-N)`
5. `proto_build.py` - cut the prototype **from the bound boards**, not from
   source, so the prototype can never carry untokenised markup
6. `sync_check.py` - assert the two artifacts carry identical pages
7. `journey_check.py` - assert every page can still reach the journey start
8. `space_audit.py` - assert every spacing value sits on the live scale

If step 1 fails, the previous good boards are restored rather than left
half-written.

**The source is the master.** A board edited by hand in the canvas is
overwritten on the next build. This is deliberate and should be stated out
loud to anyone else touching the project.

### 6. Verify against live, automatically

Three audits exist beyond the pipeline's own, and they are the reason the
build can be trusted:

- **Type fingerprint** (`fingerprint.js` + `fp_run.py` + `live_diff.py`).
  Captures every leaf text run on both live and ours - text, tag, size,
  weight, line height, colour, font - joins them on the first 38 characters of
  the text, and reports every difference. Carries a `ROLE_MISMATCH` list so
  that the same words doing different jobs on each side are reported
  separately rather than as a false difference.
- **Geometry** (`geom.js`). Vertical distance between shared landmarks on both
  sides, so "the gap under the hero" is a number, not an impression.
- **Spacing audit** (`space_audit.py`). Classifies every padding, margin and
  gap in the built boards against the live scale and fails the build on
  anything off-step.

Run these until they report zero differences, then record any remaining
difference as a **deliberate departure**, in writing, with the reason.

### 7. Publish to both artifacts, every time

Never one alone. They are two artifacts off one source and updating one leaves
the other silently stale. Publishing is a file-level patch, so only the changed
pages move.

### 8. Look at the result

Render the built page headless and **actually look at it**. Several bugs on
this project were invisible to every automated check and obvious in a
screenshot: a breadcrumb colliding with a chip, a card with a missing rule, a
grid that should have been four columns.

### 9. Commit and push

Every change, immediately, with a message that says what changed and why in
prose. The repo, the two artifacts and the public mirror are then never out of
step with each other.

### 10. Build in Figma, and check parity

**Not yet done on Oxford.** See `method/artifact-to-figma.md` for the protocol
as designed and `evolution/open-threads.md` for where it stands.
