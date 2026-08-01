# Privacy and publication

## Separate three decisions

1. **Read authority** — what private material the agent may inspect.
2. **Edit authority** — which local files or external fields it may change.
3. **Publish authority** — what may be committed, pushed, merged, or posted publicly.

Permission to read a private knowledge base does not automatically grant permission to copy it into a public repository. Permission to edit a README does not automatically grant permission to merge it.

## Public-safe evidence extraction

When private source material supports a public claim:

- abstract employer-specific details into problem types and methods;
- remove customers, incidents, code, architecture, and unpublished metrics;
- replace private project plans with already-public repository evidence;
- remove local paths, usernames, emails, phone numbers, tokens, and metadata;
- describe current work at the level the owner explicitly authorized;
- preserve uncertainty instead of making the public narrative stronger than the facts.

## Sensitive patterns to scan

- Windows drive paths and user directories;
- `/Users/...`, `/home/...`, `.codex`, `AppData`, and temporary paths;
- access tokens, API keys, secrets, SSH private keys;
- private email and phone details;
- employer and customer names not already authorized;
- private repository and product names;
- personal knowledge-base paths and note titles;
- real-name mappings the owner keeps separate from public identities;
- image metadata and SVG comments.

## Public case studies

Use public commits, public profile content, public repositories, and owner-approved feedback. Do not publish private planning documents verbatim.

Explain rejected ideas without exposing private context. Focus on the design hypothesis, observed rendering, and decision.

## Reference-profile copyright

- Link to public profiles and summarize transferable mechanisms.
- Do not copy complete READMEs or large visual assets.
- Use screenshots only when necessary for commentary and when the usage is acceptable.
- Credit sources and record the observation date when the exact state matters.
- Do not redistribute logos, fonts, or templates without compatible licenses.

## Git safety

- Inspect the repository and worktree before staging.
- Stage only task files.
- Keep render outputs and temporary scripts ignored.
- Search the staged diff for secrets and local paths.
- Prefer a review branch and PR for existing public repositories.
- Re-check the live result after merge.
- Remember that deleting a secret in a later commit does not erase it from Git history.

## Automation security

- Pin third-party Actions to reviewed commit SHAs.
- Grant minimum permissions.
- Use repository secrets rather than embedded credentials.
- Keep generated output isolated.
- Avoid workflows that rewrite the whole default branch.
- Make failures visible without destroying the last valid output.

## Publication report

State:

- which private sources informed the work;
- what was generalized or omitted;
- what public facts were used;
- what files and external surfaces changed;
- what remains uncertain;
- what validation was completed;
- whether the user must make any further privacy or legal choice.
