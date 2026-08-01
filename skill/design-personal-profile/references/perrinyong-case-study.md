# PerrinYong GitHub Profile: an iteration case study

## Contents

- Goal and content contract
- Iteration phases
- Retained structure
- Rejected and limited hypotheses
- Reusable lessons
- Evidence boundary

## Goal and content contract

The profile needed to remain truthful to a cross-platform software engineer and product builder, make open-source work easier to understand, improve visual quality, and support follower conversion without turning into a generic widget dashboard.

The content contract stabilized around:

- one identity: Cross-Platform Software Engineer & Product Builder;
- one promise: turning complex workflows into reliable software;
- public engineering proof across languages, platforms, engines, delivery, and agent systems;
- CrewBee and PilotDeck as primary work, later joined by the public Waggle project;
- AI as an engineering multiplier rather than the whole identity.

## Iteration phases

### 1. Content convergence before styling

Early copy exposed too many equal identities: AI agents, cross-platform systems, game engines, product work, and creative technology. The first successful move was to establish one durable identity and let projects become evidence.

**Lesson:** freeze the content contract before a visual reference can re-expand it.

### 2. Restrained technology and East Asian visual direction

The design explored hero art, capability maps, project cards, knowledge previews, and status panels using deep ink backgrounds, muted blue-gray lines, and rare warm accents.

Multiple generated hero images did not feel authentic. They were removed rather than defended. A later minimal custom SVG header succeeded because it was simpler, owned, and integrated with the page.

**Lesson:** detailed generation prompts do not replace taste and owner recognition.

### 3. Removing explanatory design artifacts

`Selected systems`, project-showcase graphics, and `System Pulse` looked designed but created new problems:

- the section label was not obvious, especially across cultural context;
- links and visuals repeated project meaning;
- status text was too small;
- a sentence explaining how the pulse was generated exposed implementation thinking rather than visitor value.

They were replaced by direct project descriptions.

**Lesson:** a completed component still has to pass the information-gain test.

### 4. Restoring engineering credibility

The engineering toolbox was once folded or displaced by relationship diagrams. The owner correctly identified it as a high-priority credibility surface. It returned as a visible custom SVG plus searchable text.

**Lesson:** minimalism is maturity-dependent. A growing engineering profile may need explicit capability proof.

### 5. Adding the contribution snake

The README remained on `main`; a workflow generated light and dark contribution SVGs into `output`. The distinction had to be explained to the maintainer, though not to profile visitors.

**Lesson:** implementation architecture belongs in maintenance documentation, not visitor copy.

### 6. Expanding case research

Research moved beyond an old awesome list to high-follower searches, trending developers, GitHub Stars, and active frontend/open-source ecosystems.

Many influential profiles had no custom README or only plain text. Complex visuals were not a shared growth pattern.

**Lesson:** the profile is a comprehension and conversion layer; projects, content, and reputation produce discovery.

### 7. Learning from OfficialCodeVoyage

The useful reference qualities were visual immediacy, icon consistency, dense grouping, section cadence, and symbolic recognition.

An iteration copied more colorful standard icons. It looked closer to the reference but lost the owner's muted, elegant identity, so the custom toolbox was restored.

**Lesson:** transfer rhythm and organization separately from palette and personality.

### 8. Replacing repeated centering with left alignment

The opening had centered identity, navigation, proof tags, animations, icons, and explanations. Each short block occupied a full row, creating a sparse opening and a dense lower page.

The main narrative moved to the left. A capability-connection diagram, a meaningless icon strip, and redundant explanatory visuals were removed. Centering remained only for compact closing content.

**Lesson:** centering is a scarce emphasis resource, not a default for long content.

### 9. Removing repetition and compressing projects

- The custom header already displayed `YONG`, so `Hi, I'm Yong` was removed.
- Mobile navigation wrapping was corrected.
- CrewBee, PilotDeck, and Waggle summaries were reduced to one sentence each.

**Lesson:** repeated meaning creates visual hierarchy as well as reading cost.

### 10. Balancing hero, text, and image spacing

Source inspection suggested small gaps, but the contribution SVG had its own transparent canvas. Blank line hacks would have exaggerated mobile whitespace.

The final fix used a paragraph wrapper around the hero for stable breathing room and a div around the proof block to remove an unnecessary paragraph margin. The branch rendering was measured and inspected before merge.

**Lesson:** spacing is the combination of DOM margins and asset canvas geometry.

## Retained structure

```text
restrained custom SVG header
→ left-aligned identity, promise, navigation
→ compact credibility statement and tags
→ contribution snake
→ custom engineering toolbox and searchable summary
→ three one-sentence projects
→ content themes, working principles, personality, contact
→ one centered closing invitation
```

## Rejected and limited hypotheses

| Hypothesis | Result | Revised rule |
|---|---|---|
| More visual assets create a more premium page | Rejected | Require a distinct information job |
| Abstract labels create product sophistication | Rejected | Prefer familiar labels |
| Generated hero art can be accepted from prompt quality | Not established | Owner recognition and integration decide |
| Skill icon walls are always generic | Limited | Custom, restrained, relevant icons can build trust |
| The toolbox should be folded for minimalism | Rejected at this stage | Keep core credibility visible when needed |
| Centering is inherently portfolio-like and premium | Rejected for long content | Reserve centering for compact focus |
| Dynamic status always communicates life | Conditional | Require familiar meaning, truthful data, maintenance |
| Copying a high-follower page improves growth | Unsupported | Profile form is not a growth cause |

## Reusable lessons

1. Real visual work cannot close through logical reasoning alone.
2. Translate owner reactions such as sparse, cluttered, cheap, or inauthentic into testable variables.
3. Reverting an icon set or removing a hero is valid convergence.
4. Late-stage one-problem pull requests reduce regression and preserve learning.
5. Keep process complexity in design records; show visitors the person, proof, and path.

## Evidence boundary

This case strongly supports the workflow for this owner. It does not prove that left alignment, dark themes, or one-sentence projects are universally optimal. Test across different professions, visual identities, cultures, and maturity levels.
