---
name: design-personal-profile
description: Design, audit, implement, and iteratively refine GitHub Profiles and other personal homepages using evidence-led positioning, information architecture, coherent visual systems, real-platform rendering, responsive review, and privacy-safe publication. Use when an agent needs to create or improve a profile README, developer homepage, portfolio landing page, personal positioning, project showcase, profile visual assets, profile SEO, or visitor-to-follower conversion path.
---

# Design Personal Profile

Build personal profiles around four things: identity, promise, proof, and action. Treat visuals as an interface for those decisions, not as decoration or a substitute for evidence.

## Route the task

1. Identify the platform: GitHub Profile, personal site, portfolio, LinkedIn, or another public homepage.
2. Identify the requested scope: audit only, content only, visual only, implementation, or full publish workflow.
3. Resolve edit and publication authority before changing external state.
4. Read only the references needed for the task:
   - Read [methodology.md](references/methodology.md) for full redesigns or ambiguous requests.
   - Read [content-architecture.md](references/content-architecture.md) when positioning, copy, projects, or page structure may change.
   - Read [visual-system.md](references/visual-system.md) for layout, style, imagery, iconography, rhythm, or motion.
   - Read [github-implementation.md](references/github-implementation.md) for Profile README, SVG, Actions, anchors, or contribution animations.
   - Read [platform-adaptation.md](references/platform-adaptation.md) when adapting one identity across GitHub, websites, and professional networks.
   - Read [growth-and-discovery.md](references/growth-and-discovery.md) for follower growth, repository SEO, discovery, and conversion.
   - Read [case-library.md](references/case-library.md) before selecting or comparing reference profiles.
   - Read [review-checklist.md](references/review-checklist.md) for audits and before publishing.
   - Read [privacy-and-publication.md](references/privacy-and-publication.md) whenever private source material or public publishing is involved.
   - Read [perrinyong-case-study.md](references/perrinyong-case-study.md) when a concrete multi-round example would clarify a tradeoff.

## Execute the workflow

### 1. Resolve truth and boundaries

- Read the current profile and its real rendered page.
- Gather durable career evidence, public projects, current work, target audience, and maintained links.
- Separate verified facts, public proof, current experiments, preferences, and private material.
- Do not infer permission to publish private notes, employer details, personal identifiers, or unreleased projects.
- Use [profile-brief.template.yaml](assets/profile-brief.template.yaml) when the source material is broad or contradictory.

### 2. Freeze the content contract

Define before styling:

- one primary identity;
- one durable value proposition;
- two to four complementary proof points;
- two to four next actions;
- stable content themes that explain why someone should return or follow;
- information that must remain private or subordinate.

Keep stable career evidence above current technology fashion. Describe unvalidated directions as current work or exploration, not as established identity.

### 3. Capture the baseline

- Save desktop and mobile screenshots of the real platform.
- Check both color schemes when theme-specific assets exist.
- Record broken images, horizontal overflow, page height, and where the first substantive project appears.
- Run `scripts/audit_profile.py` for a local README.
- Run `scripts/verify_links.py` before and after implementation.
- Use `scripts/render_profile.mjs` when Playwright is available.

Do not use a local Markdown preview as the final visual authority.

### 4. Fix structure before decoration

- Remove repeated identity statements, repeated project links, and headings that invent unnecessary concepts.
- Use familiar labels such as `Projects`, `Latest writing`, and `Currently building`.
- Make continuous reading left-aligned by default. Reserve centered layout for one short focal block, compact social links, or a closing line.
- Keep project summaries to one scannable sentence. Put details in project repositories.
- Give engineering capabilities visible weight when projects or reputation do not yet establish them.
- Choose a structure from [assets/readme-structures](assets/readme-structures) only after the content contract is stable.

### 5. Choose one visual mother style

- Derive the style from the person's work, personality, audience, and assets.
- Choose one dominant visual grammar and at most one supporting influence.
- Use one primary focal asset. Require every additional image, card, icon row, or animation to add distinct information.
- Preserve theme consistency across colors, line weight, corner radius, icon containers, type hierarchy, and image density.
- Prefer real product visuals or original work over abstract technology imagery.
- Reject generated hero art that the owner does not identify with, even if it is technically polished.

Use [theme-tokens.template.json](assets/theme-tokens.template.json) to record visual decisions.

### 6. Implement the smallest meaningful iteration

- Change one or two explainable variables per iteration.
- Preserve content that the user declared stable.
- Use semantic HTML containers and platform defaults before adding brittle spacing hacks.
- Keep searchable text and meaningful `alt` text when visuals summarize content.
- Keep generated assets separate from authored source; for GitHub contribution animations, publish artifacts to an output branch while keeping the Profile README on the default branch.
- Do not expose design rationale, generation pipelines, or internal notes in the visitor-facing page.

### 7. Review the real rendering

Review in this order:

1. first visual focus;
2. identity and proof hierarchy;
3. alignment and grid;
4. density and vertical rhythm;
5. color, imagery, and icon consistency;
6. mobile wrapping and narrow columns;
7. links, images, anchors, accessibility, and automation health.

Translate subjective feedback into testable variables:

- `sparse` → too many full-width centered blocks, excessive section gaps, or too little proof;
- `cluttered` → competing centers, mixed styles, repeated information, or excess components;
- `cheap` → generic widgets, neon effects, inconsistent assets, or AI-poster imagery;
- `hard to understand` → unfamiliar labels, tiny image text, abstraction, or long project copy;
- `doesn't feel like me` → mismatch between visual style and the owner's identity or culture.

Use [review-log.template.md](assets/review-log.template.md) to preserve the hypothesis, change, evidence, and decision.

### 8. Validate and publish

- Run the full gate in [review-checklist.md](references/review-checklist.md).
- Verify dark and light assets, desktop and mobile, links, images, anchors, and overflow.
- Inspect the exact diff and exclude temporary screenshots, tokens, private paths, and unrelated changes.
- Publish only when explicitly authorized. Prefer a reviewable branch and pull request for an existing repository.
- Re-check the live profile after merge because caching and platform rendering can differ from branch previews.

### 9. Record what generalized

Report:

- facts and references used;
- what was retained, removed, replaced, or deferred;
- what user feedback changed;
- which conclusions are platform facts, case observations, or untested hypotheses;
- remaining uncertainty and the next evidence needed.

Do not claim that profile complexity, visual polish, or a specific widget causes follower growth. Treat the profile as a comprehension and conversion layer supported by real projects, content, and community activity.

## Use bundled tools

```bash
python scripts/audit_profile.py README.md
python scripts/verify_links.py README.md
npm install
npx playwright install chromium
node scripts/render_profile.mjs https://github.com/USERNAME --out-dir profile-report
```

The scripts produce evidence. They do not decide whether a page is authentic, beautiful, or appropriate for the owner.
