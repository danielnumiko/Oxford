# Oxford live tokens -> Sitekit naming

Read out of **Still Water** (`mYwZcEQDxd1UzJBfNLATgf`) on 11 December 2026, the
furthest-evolved Sitekit fork. Winchester has no file key on record, so Still
Water was used; the two should agree, being forks of the same base.

The Oxford names on the left are the live ox.ac.uk CSS custom properties and
stay the source of truth. The Sitekit names on the right are aliases, declared
in every theme scope by `build/ox_sheet.py`, so a board can be authored in
either naming and the Figma rebuild is a lookup rather than a translation.

**The mapping of the three Core colours is a proposal, not something read off a
file.** Oxford's `--primary` is a ground and `--accent` is the brand colour, so
they are matched to `Core/Default` and `Core/Foreground strong` respectively.
Worth confirming before it is built into Figma.

## Colour

| Oxford (live) | Sitekit / Still Water | CSS alias |
|---|---|---|
| `--border` | `Core/Border` | `--core-border` |
| `--primary` | `Core/Default` | `--core-default` |
| `--themed-text` | `Core/Foreground` | `--core-foreground` |
| `--accent` | `Core/Foreground strong` | `--core-foreground-strong` |
| `--button-default-background` | `Button/Primary/Default/BG` | `--button-primary-default-bg` |
| `--button-default-border` | `Button/Primary/Default/Border` | `--button-primary-default-border` |
| `--button-default-icon` | `Button/Primary/Default/Icon` | `--button-primary-default-icon` |
| `--button-default-text` | `Button/Primary/Default/Text` | `--button-primary-default-text` |
| `--button-disabled-background` | `Button/Primary/Disabled/BG` | `--button-primary-disabled-bg` |
| `--button-disabled-border` | `Button/Primary/Disabled/Border` | `--button-primary-disabled-border` |
| `--button-disabled-icon` | `Button/Primary/Disabled/Icon` | `--button-primary-disabled-icon` |
| `--button-disabled-text` | `Button/Primary/Disabled/Text` | `--button-primary-disabled-text` |
| `--button-focus-background` | `Button/Primary/Focus/BG` | `--button-primary-focus-bg` |
| `--button-focus-border` | `Button/Primary/Focus/Border` | `--button-primary-focus-border` |
| `--button-focus-icon` | `Button/Primary/Focus/Icon` | `--button-primary-focus-icon` |
| `--button-focus-text` | `Button/Primary/Focus/Text` | `--button-primary-focus-text` |
| `--button-hover-background` | `Button/Primary/Hover/BG` | `--button-primary-hover-bg` |
| `--button-hover-border` | `Button/Primary/Hover/Border` | `--button-primary-hover-border` |
| `--button-hover-icon` | `Button/Primary/Hover/Icon` | `--button-primary-hover-icon` |
| `--button-hover-text` | `Button/Primary/Hover/Text` | `--button-primary-hover-text` |
| `--button-pressed-background` | `Button/Primary/Pressed/BG` | `--button-primary-pressed-bg` |
| `--button-pressed-border` | `Button/Primary/Pressed/Border` | `--button-primary-pressed-border` |
| `--button-pressed-icon` | `Button/Primary/Pressed/Icon` | `--button-primary-pressed-icon` |
| `--button-pressed-text` | `Button/Primary/Pressed/Text` | `--button-primary-pressed-text` |
| `--tag-background` | `Button/Tags/Default/BG` | `--button-tags-default-bg` |
| `--tag-text` | `Button/Tags/Default/Text` | `--button-tags-default-text` |
| `--link-underline` | `Button/Text link/Default/Underline or icon` | `--button-text-link-default-underline` |
| `--body` | `Type/Body` | `--type-body` |
| `--heading` | `Type/Heading` | `--type-heading` |

## No counterpart

**Oxford has, Sitekit does not** - would need adding to the Figma variable set:

| Oxford | what it does |
|---|---|
| `--hero-caption-background` | image-credit caption sitting over a hero |
| `--hero-caption-text` | image-credit caption sitting over a hero |
| `--hero-caption-icon` | image-credit caption sitting over a hero |
| `--button-*-focus-*` | Still Water models Default/Hover/Pressed/Disabled only, no Focus state |
| `--button-*-icon` | Still Water buttons carry BG/Text/Border, no separate icon colour |

**Sitekit has, Oxford does not** - leave unbound rather than inventing a value:

| Sitekit | note |
|---|---|
| `Core/Foreground muted` | Oxford has no muted foreground in the theme layer |
| `Core/Foreground contrast` | |
| `Button/Secondary/*` | Oxford's live token set is one button family, not a Primary/Secondary split. The boards' `.btn.out` is a styling variant, not a second token track. |

## Modes

Still Water runs **seven flat colour modes** - light, dark, purple, teal, green,
red, burgundy - each with the full token set behind it, and applies the theme to
the header, hero and CTA slice.

Oxford runs a **3 x 2 matrix**: three themes (default, undergraduate, graduate)
each in light and dark. Flattened for Figma that is six modes:

- **default light** - `--primary` #E0EDF9, `--accent` #1D42A6, `--heading` #1E3E8A

- **default dark** - `--primary` #002147, `--accent` #B9D6F2, `--heading` #E0EDF9

- **undergraduate light** - `--primary` #EFECFB, `--accent` #1D42A6, `--heading` #1E3E8A

- **undergraduate dark** - `--primary` #1D42A6, `--accent` #DED9F7, `--heading` #EFECFB

- **graduate light** - `--primary` #F2D25E, `--accent` #15616D, `--heading` #175662

- **graduate dark** - `--primary` #15616D, `--accent` #F2D25E, `--heading` #FBF2CA

Live pages set `body[data-theme="undergraduate"]`; the header and footer regions
set `data-theme="default"`, which is where the Oxford navy and the cyan CTA come
from. So Oxford already does what the Still Water spec describes - a themed page
whose chrome carries its own theme - it just arrived there by a different route.

