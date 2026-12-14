# Token notes

## The central fact

**Oxford's semantic token layer was not designed here. It was already shipping.**

ox.ac.uk's production Drupal theme CSS carries Numiko's own 32-name token
contract across six theme scopes. That means this project had access to
something none of the Figma-first forks have: a **two-year-old production
instance of the Sitekit token contract**, with every value settled by real use.

The job was therefore not to invent tokens but to read them accurately and
bind the boards to them.

## Re-theme decisions

There was no re-theme. Oxford is not a fork being dressed in a client's
colours; it is a reproduction of a site that already has them. The decisions
were about **which layer to bind to**, not which colour to use.

**Bind arbitrary values to primitives, roles to semantics.** A semantic name
means a different colour in every scope. Reaching for `--accent` to colour an
arbitrary inline style asserts that the thing plays the accent role, which may
be false in another scope. `--oxford-blue-950` asserts only the colour. The
boards therefore bind colour to primitives by default and to semantic names
only where the role is genuinely the point.

Result at the last full audit: **95% of colour, 92% of type, 99% of spacing**
bound to names Oxford itself declares.

What stays unbound is deliberate and is the known remaining inaccuracy: 193
colours and 214 font sizes that match nothing live, concentrated in the 18
hero-option exploration boards - including `#6B7280`, which is Tailwind's grey
and not an Oxford colour at all.

## New theme track

None added. Oxford's six scopes are live's six scopes.

## The one genuinely new token: `--keyline` (NEW)

Worth graduating into the Sitekit master.

Live rules hairlines with `#61615F` on light grounds (its own CSS calls this
`surface-primary-keyline`) and `rgba(255,255,255,.1)` on dark. **Neither has a
name in the shipped token layer.** The practical consequence was that rules got
drawn three different ways across the boards: a hardcoded `#C9C9CE` in the
stylesheet, `--body` at full strength on the accordion, and `--body` at 30%
opacity in the hero. All three looked plausible in isolation and none matched
live.

```css
:root { --keyline: #61615F }
[data-component-theme=dark], .ond { --keyline: rgba(255,255,255,.1) }
```

Every rule now says `var(--keyline)` and lands correctly on whichever ground it
sits on. The value is live's; only the name is new. This is the cleanest
example on the project of the general lesson below.

## Binding approach

Binding is **automated and re-run on every build**, never done by hand:

- `snap_spacing.py` rewrites spacing literals onto the two live scales
- `align_rest.py` rewrites colour, type and radius literals onto live names
- a radius pass turns any `border-radius: Npx` into `var(--radius-N)`
- `space_audit.py` then fails the build if any spacing value is off-scale

Because it re-runs, a hand-written literal cannot survive. That is the point:
the discipline lives in the pipeline rather than in anyone's attention.

## Lessons on tokens

1. **Read tokens from the stylesheet, never from a screenshot.** Three values
   on this project were sampled from images and all three were wrong by one or
   two digits: `#25D2FF` for `#26D2FF`, `#DFEDF9` for `#E0EDF9`, `#F2D25F` for
   `#F2D25E`. Screenshots carry colour-managed, compressed pixels.

2. **Check a colour against the primitive ramps before calling it invented.**
   Several values recorded as "invented" on this project turned out to be
   named primitives: `#49B6FF` is `cerulean-400`, `#F2F0F0` is
   `off-white-100`, `#61615F` is `ash-grey-600`. The primitive layer is ten
   times bigger than the semantic one (286 values against 32).

3. **A missing token name is a real defect, not a cosmetic one.** The keyline
   case shows the mechanism: with no name, three authors invent three values,
   each defensible, none right. Finding the concept that has no name is worth
   more than retheming the ones that do.

4. **Spacing can be tokenised without custom properties.** Oxford's is, as
   utility classes. A grep for `--` spacing properties returns nothing and
   would have led to the wrong conclusion that spacing was untokenised.

5. **Fluid scales need a stated reference viewport.** Measured anywhere between
   320 and 1920, every value is a fraction of two endpoints. At 1920 every
   value equals the declared maximum. Pick the end, write it on the cover, and
   measure only there.

6. **Record the gap in both directions.** `tokens.json` → `noCounterpart`
   lists what Oxford has that Sitekit lacks *and* what Sitekit has that Oxford
   lacks. The second list is what stops someone inventing a value to fill a
   hole that should stay empty.
