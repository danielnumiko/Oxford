# Component catalogue

Every component in the Sitekit master, organised by the page it lives on. This
is the full inventory; for a component's inner token bindings, open it in Figma
or inspect via the Plugin API. `SET` = COMPONENT_SET (has variants), `CMP` =
single COMPONENT.

> Node IDs live in [`component-model.json`](component-model.json) (which also
> maps each component to its Confluence spec and Drupal name — see
> [sources-of-truth.md](sources-of-truth.md)). A file duplicate preserves node
> IDs, but prefer resolving by **name and page** — treat IDs as a convenience
> anchor, not a guarantee.

## 🛠️ Foundations / UI (atoms)

| Component | Type | Variant axes |
|---|---|---|
| `Button` | SET | `Primary/Secondary`, `State` |
| `Icon Button` | SET | `Primary/Secondary`, `State` |
| `Standalone link` | SET | `State` |
| `Inline link` | SET | `State` |
| `List item` | SET | `Property 1` |
| `Menu links` | SET | `State`, `Active` |
| `Dropdown` | SET | `Variant` |
| `Text input` | SET | `Input type`, `State` |
| `Text input with validation` | SET | `State` |
| `Checkbox` | SET | `Selected`, `State` |
| `Radio button` | SET | `Selected`, `State` |
| `Binary inputs` | SET | — |
| `Date Picker` | SET | `State` |
| `Search` | SET | `Variant` |
| `Tag` | SET | `Status`, `Added` |
| `Alert` | SET | `Warning level` |
| `Accordion section header` | SET | `State`, `Open` |
| `Data table` | SET | `Content type` |
| `Divider` | SET | `Property 1` |
| `Pagination` | SET | `768+` |
| `Carousel controls` | CMP | — |

## 🛠️ Foundations / Icons

~69 single components named `icon/*` (e.g. `icon/search`, `icon/menu`,
`icon/chevron-right`, `icon/calendar`, `icon/mail`, `icon/document`,
`icon/tick`, `icon/cross`, `icon/info`, `icon/positive`, `icon/negative`…), each
30×30. Full list via the Plugin API.

## 🛠️ Foundations / Graphics & Typography

| Component | Type | Notes |
|---|---|---|
| `Logo` | CMP + SET | Placeholder logo (`Property 1` variants) |
| `Image placeholder` | SET | `Variant` = Image / Video |
| `Text component` | CMP | Typography styleguide specimen |

## Content types

Each is a single **`Page`** master (1280 width), composed from Blocks + Slices.
Each page carries a Confluence-synced spec (machine name + description).

| Page | Master |
|---|---|
| Homepage | `Page` |
| Landing page | `Landing/1280` |
| Content Page | `Page` |
| Listing Page | `Page` |
| News | `News page 1280` |
| Blogs | `Blog page 1280` |
| Events | `Event page 1280` |
| Person | `Person page 1280` |

## 🧱 Blocks

| Block page | Components (type · variant axes) |
|---|---|
| Navigation block | `Nav bar` SET `Hamburger` · `Navigation` SET `Variant, Hamburger, Open` · `Ancillary links` SET `768+` |
| Footer block | `Footer` CMP |
| Breadcrumb block | `Breadcrumb` SET `768+` |
| Hero blocks | `Banner Hero` CMP · `Content Hero` SET `Media top, Summary` · `2 Column Hero` SET `Media left/right` · `Home Hero` SET `Media top` |
| Social media share block | `Social media share` CMP |
| Intro block | `Intro block` SET `State, Author image` · `Profile` SET `Variant, Image` |
| In This Section block | `In this section` SET `Variant` · `Molecule` SET `Button` |
| Jump links block | `Jump links` SET `State` |
| Alert bar block | *(composed from the UI `Alert` atom)* |
| Related block | `Related block` CMP |
| Filters/Search block | `Search results` SET `State` |
| Pagination block | `Pagination` SET `768+` |

## 🍕 Slices

Slices are grouped into Content / Teasers / Forms & CTAs / Media. Most follow the
**wrapper + `Molecule`** pattern (see [architecture.md](architecture.md)).

### Content
| Slice | Components |
|---|---|
| Rich text slice | `Rich text slice` SET `Variant` + inline parts: `Quote`, `Stat`, `Image Embed`, `Ordered List`, `Unordered List`, `Button List` SET, `Table` SET |
| Accordion slice | `Accordion slice` SET `Variant` |
| Quote slice | `Quote slice` SET `Variant` · `Quote molecule` |
| Process slice | `Process/1280` SET `Variant` · `Molecule` SET `Variant` |
| Statistics slice | `Statistics slice` SET · `Vertical statistics slice` CMP |
| Timeline slice | `Timeline slice` CMP · `Molecule` SET `Last Item` |
| Icon slice | `Icon slice` SET `Variant` · `Icons` SET · `Molecule` SET |

### Teasers
| Slice | Components |
|---|---|
| Teaser slice | `Teasers slice` SET `State` · `Teaser Molecule` SET `Columns, State` |
| Teaser carousel slice | `Teasers carousel slice` CMP · `Teaser Molecule` |
| Text only teaser slice | `Text only teaser slice` SET `Variant` · `Molecule` SET |
| News feed slice | `News feed slice` CMP · `Molecule` |
| Event teaser slice | `Events slice` SET `State` |
| Person teaser slice | `People slice` CMP · `Person Molecule` |
| List teaser slice | `List slice` CMP · `List Molecule` SET `State` |
| Listing slice | `Listing slice` SET `Filtered listing` |
| Search and results slice | `Search results slice` · `Search Molecule` · `Result Molecule` |

### Forms & CTAs
| Slice | Components |
|---|---|
| CTA slice | `CTA slice` SET `Image, Left aligned` |
| Contact list slice | `Contact list slice` SET · `Molecule` SET `Image` |
| Contact slice | `Contact slice` CMP |
| Webform slice | `Webform slice` CMP |

### Media
| Slice | Components |
|---|---|
| Media slice | `Media slice` SET `Variant` · `Media slice full width` CMP |
| Gallery slice | `Media carousel slice` SET `Variant` · `Media molecule` SET |
| Object embed slice | `Object embed slice` CMP |
| Logo slice | `Logo slice` SET `Logos` |
| Document Download slice | `Document download slice` CMP · `Molecule` SET `Image` |

## Naming conventions for new components

- Single component: `MyComponentName`.
- Variant property: `Property=Value` exactly — Figma reads `=` to identify props.
- Multiple props: `Prop1=Value, Prop2=Value` (comma-separated).
- Use the system's established axis names: `State`, `Variant`, `Columns`, `768+`,
  `Open`, `Selected`, `Primary/Secondary`, `Media left/right`.
- State values: `Default` / `Hover` / `Pressed` / `Disabled` / `Selected`
  (consistent across the system — note **`Pressed`**, not "Active").
- Repeating units get their own `Molecule` component, instanced by the wrapper.
