# ProfileCraft

Design personal profiles around **identity, evidence, aesthetics, and action**.

ProfileCraft is an agent-ready toolkit for auditing, designing, implementing, and iteratively refining GitHub Profiles, developer homepages, portfolio landing pages, and other public personal interfaces.

It grew out of a real multi-round GitHub Profile redesign where attractive ideas repeatedly failed in production: generated hero art did not feel authentic, abstract section names increased cognitive load, tiny SVG text became unreadable, centered layouts created excessive whitespace, and brighter reference-style icons erased the owner's visual identity. The useful result was not one template. It was a repeatable method for turning facts, work, personality, visual judgment, and real rendering feedback into a coherent page.

> 中文：ProfileCraft 是一套面向 Agent 的个人主页设计与美化工具体系。它不提供一张万能模板，而是从真实身份、作品证据、视觉人格和平台约束出发，通过真实渲染与多轮评审帮助主页持续收敛。

## What it includes

- An installable `design-personal-profile` skill
- Evidence-led positioning and information architecture
- Visual-system and layout guidance
- GitHub Profile README, SVG, theme, anchor, and Actions patterns
- A curated profile case library with transfer limits
- A real iteration case study, including rejected ideas and reversals
- Profile, link, image, privacy, and layout audit tools
- Desktop/mobile and dark/light Playwright rendering
- Reusable briefs, review logs, README structures, SVG starters, and workflow templates

The bundled CI workflow is shipped as a template at
`skill/design-personal-profile/assets/workflows/profilecraft-ci.yml`. Copy it to
`.github/workflows/ci.yml` when GitHub Actions is available for the repository.

## Core model

```text
Identity → Promise → Proof → Action
    ↓          ↓        ↓        ↓
 who you are  value    evidence  next step
```

Visual design comes after this contract. It should make the contract easier to perceive—not create new identities, fake evidence, or decorative complexity.

## Repository structure

```text
profile-craft/
├── skill/design-personal-profile/
│   ├── SKILL.md
│   ├── agents/openai.yaml
│   ├── references/
│   ├── scripts/
│   └── assets/
├── tests/
├── package.json
└── README.md
```

## Install the skill

Clone the repository and copy the skill folder into your agent's skill directory. For Codex:

```bash
git clone https://github.com/PerrinYong/profile-craft.git
cp -R profile-craft/skill/design-personal-profile ~/.codex/skills/
```

Then invoke it explicitly:

```text
Use $design-personal-profile to audit my GitHub Profile, preserve my factual content, and improve its visual hierarchy through real desktop and mobile rendering.
```

The skill can also be read directly by other agents that support instruction packages.

## Quick start without installing the skill

Audit a local Profile README:

```bash
python skill/design-personal-profile/scripts/audit_profile.py README.md
python skill/design-personal-profile/scripts/verify_links.py README.md
```

Render a live profile in four conditions:

```bash
npm install
npx playwright install chromium
node skill/design-personal-profile/scripts/render_profile.mjs \
  https://github.com/USERNAME \
  --out-dir profile-report
```

The renderer captures desktop/mobile and dark/light screenshots, then reports broken images, horizontal overflow, headings, and key section positions.

## What ProfileCraft optimizes

1. **Identity recognition** — Can a visitor explain who this person is?
2. **Trust formation** — Is the positioning supported by real work and capabilities?
3. **Attention structure** — Does each section have a clear role and visual weight?
4. **Authenticity** — Does the page feel like its owner rather than a public template?
5. **Action clarity** — Is the next project, article, follow, or contact path obvious?
6. **Operational quality** — Does the profile survive mobile, themes, broken resources, and future maintenance?

## What it deliberately avoids

- Fake achievements, traffic, stars, followers, or experience
- Follower-for-follower tactics
- Generic stacks of stats, streaks, trophies, typing banners, and counters
- Copying another person's visual identity
- Treating visual complexity as a cause of follower growth
- Publishing private notes or unreleased work without explicit authorization
- Pretending a GitHub README is a full web application

## Design principles

- Fix truth and hierarchy before styling.
- Give one page one primary identity and one main focal point.
- Use familiar section names unless a new concept clearly earns its cost.
- Prefer one strong visual to several weak explanatory graphics.
- Left-align continuous reading; reserve centered layout for short focal moments.
- Keep project summaries scannable and move details to project repositories.
- Treat dynamic content as a maintained product surface, not decoration.
- Validate on the real platform. Source markup is not visual truth.
- Translate subjective feedback into layout, density, color, or comprehension variables.
- Keep iteration history—including reversals—because it contains the reusable knowledge.

## Documentation map

The skill loads detailed references only when needed:

- [`methodology.md`](skill/design-personal-profile/references/methodology.md)
- [`content-architecture.md`](skill/design-personal-profile/references/content-architecture.md)
- [`visual-system.md`](skill/design-personal-profile/references/visual-system.md)
- [`github-implementation.md`](skill/design-personal-profile/references/github-implementation.md)
- [`platform-adaptation.md`](skill/design-personal-profile/references/platform-adaptation.md)
- [`growth-and-discovery.md`](skill/design-personal-profile/references/growth-and-discovery.md)
- [`case-library.md`](skill/design-personal-profile/references/case-library.md)
- [`review-checklist.md`](skill/design-personal-profile/references/review-checklist.md)
- [`privacy-and-publication.md`](skill/design-personal-profile/references/privacy-and-publication.md)
- [`perrinyong-case-study.md`](skill/design-personal-profile/references/perrinyong-case-study.md)

## Validation

```bash
python -m unittest discover -s tests -v
python C:/path/to/skill-creator/scripts/quick_validate.py \
  skill/design-personal-profile
```

## Evidence boundary

ProfileCraft's strongest claims are procedural: real rendering catches problems that source-only review misses; reducing repeated and unfamiliar concepts lowers reading burden; publication requires explicit privacy and authority checks.

Its growth claims are deliberately limited. High-follower profiles range from no README to visual dashboards. Projects, content, community, career history, and external distribution are major competing explanations. A profile is best treated as a visitor comprehension and conversion layer, not as a traffic engine by itself.

## License

MIT. See [LICENSE](LICENSE).
