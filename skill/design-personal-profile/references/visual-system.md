# Visual systems for personal profiles

## Contents

- Define the visual job
- Choose a mother style
- Build a visual grammar
- Use alignment deliberately
- Balance spacing and density
- Decide on heroes, icons, and motion
- Review subjective feedback
- Avoid generic technology aesthetics

## Define the visual job

Visual design should do one or more of the following:

1. create recognition consistent with the owner;
2. reveal information hierarchy and navigation;
3. directly prove visual or frontend capability.

It should not make a visitor learn the design concept before understanding the person.

## Choose a mother style

Possible styles include:

- native developer minimalism;
- editorial portfolio design;
- restrained industrial technology;
- warm content-creator identity;
- product-brand conversion;
- visual or interactive artwork;
- East Asian restraint, paper, ink, and negative space.

Choose one dominant source and at most one supporting influence. A page with an ink hero, a neon dashboard, colorful logo cards, and a photographic footer has no coherent visual authority.

## A reusable restrained-technology example

One real profile used an `80% advanced technology + 20% East Asian restraint` direction:

- quiet, structured, precise, modern, layered;
- deep ink backgrounds and cool charcoal surfaces;
- mist-white text and muted blue-gray structure lines;
- rare cinnabar or antique-gold accents;
- engineering-blueprint geometry with generous calm areas;
- motion that breathes rather than flashes.

Example dark tokens:

| Role | Values |
|---|---|
| Background | `#0B0E12`, `#11161C`, `#161C23` |
| Text | `#E8ECEF`, `#C8D0D6`, `#8E99A3` |
| Structure | `#7FA8B8`, `#6F8F9F` |
| Rare accent | `#B86A4A`, `#C6A96A` |

This is an example, not a universal palette. Derive each system from its owner.

## Build a visual grammar

Record:

- background and surface roles;
- primary, secondary, and accent colors;
- type hierarchy and mono-text use;
- line weight and border contrast;
- corner radii;
- icon size, container, and baseline;
- image texture and density;
- animation speed and purpose;
- dark/light transformation rules.

Use `assets/theme-tokens.template.json` as a decision record.

## Alignment

### Left alignment

Use for continuous reading, project descriptions, capability proof, and longer pages. A stable left edge reduces visual drift and matches native GitHub information patterns.

### Center alignment

Reserve for:

- one short hero statement;
- a compact icon or social row;
- a single visual artifact;
- a closing line.

Repeated centered headings, role lines, navigation, tags, icon groups, and explanations cause each small block to consume a full row. The page becomes sparse at the top and dense below.

### Two-column tables

GitHub HTML tables can create dense lower-page groups, but they do not become modern responsive grids. Keep copy short and test at a 390px viewport.

## Vertical rhythm

Do not make every gap equal. Express relationship:

- smallest inside one semantic unit;
- medium between related groups;
- largest between major sections.

Check both DOM spacing and image canvas spacing. An SVG may have a transparent top region even when the element begins immediately after the previous block.

Useful GitHub techniques:

- Wrap a hero in `<p>` to gain a stable paragraph margin.
- Use `<div>` for a proof block that should sit closer to the next image.
- Avoid blank `<br>` stacks; mobile wrapping magnifies them.
- Inspect computed bounding boxes and actual screenshots.

Treat observed values as local evidence, not templates. One profile reached a useful rhythm near 21px from hero visual to copy and 16px between copy groups, but the semantic relationship mattered more than the number.

## Hero admission

Keep a hero only if it:

- strengthens name or product recognition;
- establishes an authentic visual tone;
- is itself a high-quality work sample;
- points directly to the main product.

Remove or defer it if it is generic technology art, pushes proof below the first screen, or does not feel authentic to the owner. Generated output has no right to remain merely because producing it was expensive.

If the hero contains the name, remove the redundant greeting below it.

## Icons and capability visuals

Icons improve recognition and can support credibility. They become noise when they are generic, oversized, inconsistent, or unrelated to the main identity.

Rules:

- show only relevant technologies;
- normalize container, radius, size, internal scale, and baseline;
- harmonize saturation with the page palette;
- retain searchable text and meaningful `alt` descriptions;
- do not use icons to explain project meaning;
- prefer custom or carefully curated sets when personality matters.

Copying a bright reference page's icons can improve immediate contrast while erasing a restrained owner's identity. Transfer rhythm and organization separately from color.

## Images and diagrams

Prefer:

1. real product visuals;
2. original visual or interactive work;
3. a single high-quality brand asset;
4. abstract explanatory diagrams only when they add a relationship not clear in text.

Reject diagrams whose labels are too small, duplicate the copy, or require their own explanatory paragraph.

## Motion

Use motion to show real life:

- contributions;
- releases;
- latest writing or videos;
- current work;
- an interaction that is itself the project.

A contribution snake works because its GitHub context is familiar. A custom status panel fails when the label is unfamiliar, the text is tiny, or the data is not useful.

Prefer slow, light, purposeful motion. Avoid flashing, code rain, particle wallpaper, and animation that competes with reading.

## Translate subjective feedback

| Feedback | Inspect |
|---|---|
| Sparse | centered full-width blocks, excess gaps, weak proof, large intrinsic image whitespace |
| Cluttered | competing focal points, repetition, mixed visual languages, too many modules |
| Cheap | generic widgets, neon, AI-poster imagery, inconsistent icons |
| Dark or dull | contrast hierarchy, accent use, icon legibility—not just saturation |
| Hard to understand | abstract labels, small image text, long descriptions, extra concepts |
| Not authentic | mismatch between style and the owner's work, culture, or preferences |

Change one or two variables, render again, and ask whether the feeling changed.

## Common low-quality signals

- neon purple/blue glow combined with glassmorphism;
- robot faces, AI brains, chips, code rain, and future cities;
- multiple unrelated illustration and screenshot styles;
- every section designed as a hero;
- large empty areas with no hierarchy purpose;
- decorative English names used to sound premium;
- design and generation explanations in the finished page.
