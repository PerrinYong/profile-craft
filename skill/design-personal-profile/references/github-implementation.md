# GitHub Profile implementation

## Contents

- Platform model
- Theme-aware images
- Anchors and semantic HTML
- Contribution animation branches
- SVG quality
- Tables and mobile
- Dynamic content
- Real rendering and publication

## Platform model

A GitHub Profile README is rendered from the root `README.md` of a public repository whose name matches the account name. It is processed Markdown and permitted HTML, not an arbitrary web runtime.

Appropriate features:

- headings, paragraphs, lists, links;
- `picture`, `details`, tables, `kbd`, and simple HTML structures;
- PNG, GIF, and SVG;
- theme-aware assets;
- Actions-generated Markdown or SVG;
- links to Issues, Discussions, Projects, Pages, and external sites.

Move JavaScript, Canvas, WebGL, filtering, and complex responsive interfaces to GitHub Pages or a personal site. Keep the README as a preview and navigation surface.

## Theme-aware images

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/header-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/header-light.svg" />
  <img src="./assets/header-dark.svg" alt="Name — concise positioning" width="100%" />
</picture>
```

Requirements:

- include a fallback `img`;
- keep dimensions and composition consistent;
- use meaningful alt text;
- avoid fragile custom font dependencies;
- test both schemes in actual GitHub rendering.

## Anchors

GitHub generates heading anchors, but punctuation, duplicate headings, and platform prefixes can make assumptions brittle. Use an explicit anchor when navigation stability matters:

```html
<a id="projects"></a>

## Projects
```

Click every navigation link after publication. GitHub's rendered DOM may expose `user-content-` prefixes even when the source uses a simpler ID.

## Semantic HTML and spacing

GitHub removes most custom styling. Use the browser's supported semantic defaults:

```html
<p>
  <picture>...</picture>
</p>

<p>
  <strong>Role</strong><br />
  <em>Core proposition.</em>
</p>

<div>
  <strong>Proof statement</strong><br />
  <kbd>Evidence A</kbd> <kbd>Evidence B</kbd>
</div>
```

- Paragraphs typically carry bottom margin.
- Divs can keep a proof block closer to the next image.
- `<br />` should break lines inside a semantic unit, not build empty space.
- Image viewBox whitespace can dominate perceived spacing.

## Contribution snake and the output branch

Keep authored profile content on the default branch. Publish generated SVG artifacts to a separate output branch:

```text
main
├── README.md
└── .github/workflows/contribution-snake.yml

output
├── github-contribution-grid-snake.svg
└── github-contribution-grid-snake-dark.svg
```

The README references raw files from `output`; it is not itself published to `output`.

Use the template at `assets/workflows/contribution-snake.yml`. It ships with reviewed commit pins; review and update those pins deliberately rather than replacing them with floating tags. Keep permissions minimal, and let the output branch contain only generated artifacts.

## SVG quality

- Use local version-controlled SVG for critical identity assets.
- Normalize viewBox, dimensions, corner radius, line weight, and color tokens.
- Keep image text sparse and readable at roughly 800px width.
- Inspect transparent margins in the canvas.
- Provide dark/light variants and textual fallback.
- Remove local paths, private names, editor metadata, and sensitive comments.
- Prefer system font stacks or path outlines where exact rendering is essential.

## Tables and mobile

HTML tables create columns but do not become modern responsive layouts. At narrow widths:

- columns can remain side by side;
- long paragraphs become very narrow;
- nested lists and images become dense.

Use tables for compact lower-page information, not for the main first-screen narrative. Always test around 390px.

## Dynamic-content admission

Use automated content only when:

1. the public data source is stable;
2. the label is immediately familiar;
3. a failure preserves the last correct result;
4. commits occur only when output changes;
5. freshness and source boundaries are visible;
6. maintenance cost is lower than visitor value.

Good candidates: Recent releases, Latest writing, Currently building. Avoid empty dashboards, obscure status concepts, and third-party cards that become unavailable.

## Real rendering

Minimum matrix:

- desktop dark;
- desktop light;
- mobile dark;
- mobile light.

Check:

- core images complete with nonzero natural width;
- no horizontal overflow;
- internal anchors and external links;
- first substantive project position;
- hero and project text readability;
- table behavior;
- sticky-header overlap;
- cache behavior after merge.

Run:

```bash
python scripts/audit_profile.py README.md
python scripts/verify_links.py README.md
node scripts/render_profile.mjs https://github.com/USERNAME --out-dir profile-report
```

## Publication workflow

```text
inspect default branch and worktree
→ create an isolated branch
→ change one explainable issue
→ run source checks
→ push and preview on GitHub
→ review desktop/mobile screenshots
→ merge
→ validate the live Profile
```

Exclude temporary screenshots, render scripts, credentials, local paths, and private source material from the public diff.
