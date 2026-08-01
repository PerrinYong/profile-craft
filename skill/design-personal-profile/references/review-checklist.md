# Review and release checklist

## Hard release gates

Do not publish when any item fails:

- factual or privacy error;
- primary identity cannot be identified;
- core image is broken;
- major link is wrong;
- horizontal overflow hides content;
- mobile core content is unreadable;
- dynamic data is stale or misleading;
- publication authority is missing.

## Truth and permission

- [ ] Names, roles, years, project states, and skills are accurate.
- [ ] Current exploration is not described as proven success.
- [ ] Employer, customer, private project, and personal data remain protected.
- [ ] Public links and assets are authorized.
- [ ] The requested action includes permission to edit, commit, push, or merge as applicable.

## Identity and content

- [ ] The first screen presents one primary identity.
- [ ] The promise states a problem, audience, or outcome.
- [ ] Two to four proof points support the identity.
- [ ] Project descriptions are one scannable sentence.
- [ ] Capability visibility matches the owner's maturity and audience.
- [ ] The visitor has clear next actions.
- [ ] Bio, hero, heading, and opening copy do not repeatedly state the same thing.

## Information architecture

- [ ] Section labels are familiar or immediately explained.
- [ ] No intermediate concept adds more explanation than value.
- [ ] Each section has one primary job.
- [ ] Important work is not delayed by repeated centered blocks.
- [ ] Top and lower sections do not have a sudden density mismatch.
- [ ] Native platform information is not reproduced without reason.

## Visual system

- [ ] One primary focal point is obvious.
- [ ] Color, icons, lines, radius, and type feel like one system.
- [ ] Continuous content shares a stable left edge.
- [ ] Centering is reserved for compact focal moments.
- [ ] Negative space communicates grouping rather than emptiness.
- [ ] Image text is readable at actual width.
- [ ] Icons share container, size, and baseline.
- [ ] Dark and light themes preserve hierarchy.
- [ ] Removing decoration would not destroy meaning.

## Technical quality

- [ ] Core images have nonzero natural width.
- [ ] Internal anchors resolve.
- [ ] External links resolve or are intentionally excluded.
- [ ] No horizontal overflow occurs at desktop or mobile widths.
- [ ] 390px layout keeps navigation, projects, and columns readable.
- [ ] SVG viewBox does not create accidental large blank areas.
- [ ] Searchable text and meaningful alt text remain.
- [ ] Third-party Actions are pinned and use minimum permissions.
- [ ] Automation failures preserve the last correct result.

## Growth and discovery

- [ ] Repository name, description, topics, README, demo, and preview agree.
- [ ] Pinned projects support the current identity.
- [ ] A real discovery source exists outside the profile.
- [ ] The action request is concrete and restrained.
- [ ] Stats and follower counts are not presented as intrinsic value.

## Unfamiliar-reader test

After a short view, ask:

1. Who is this person?
2. What durable problem do they solve?
3. What are the two most important proof items?
4. What technical or method evidence was visible?
5. What would you click next?
6. What felt confusing, repeated, generic, or inauthentic?

If the answers focus on abstract visuals, counters, and long tool lists rather than identity and work, revise.

## Common anti-patterns

- Abstract labels such as `Selected systems` that require interpretation.
- Small-text diagrams that duplicate readable copy.
- Visitor-facing explanations of how a panel was generated.
- Many consecutive centered full-width blocks.
- Icon rows without new meaning.
- Capability diagrams that repeat the narrative.
- Bright reference-style icons that erase the owner's theme.
- Hero images retained because they took effort to create.
- A greeting that repeats the name already shown in the hero.
- Project summaries that contain internal architecture.
- Collapsing core credibility evidence for superficial minimalism.
- Judging spacing from source instead of the rendered canvas.
- Dynamic data added only to make the page look active.
- Claiming a widget or visual layout will cause follower growth.

## Automated checks

Run:

```bash
python scripts/audit_profile.py README.md
python scripts/verify_links.py README.md
node scripts/render_profile.mjs https://github.com/USERNAME --out-dir profile-report
```

Automation can detect structure, links, images, and overflow. It cannot decide whether the profile feels authentic to its owner.
