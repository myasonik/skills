---
name: domain-modeling
description: Use when a term is fuzzy or has two meanings, when you edit GLOSSARY.md, or when you record a decision that is hard to reverse.
---

# Domain modeling

## Read and follow

1. `/home/myasonik/Workspace/absentee/skills/vendor/mattpocock-skills/skills/engineering/domain-modeling/SKILL.md`, the whole file.
2. `/home/myasonik/Workspace/absentee/skills/vendor/mattpocock-skills/skills/engineering/domain-modeling/GLOSSARY-FORMAT.md`, the whole file.
3. `/home/myasonik/Workspace/absentee/skills/vendor/mattpocock-skills/skills/engineering/domain-modeling/ADR-FORMAT.md`, the whole file.

## Our changes

- A word that users see in the UI is UX. The owner settles it in an absentee project, and the owners settle it in a Product repo.
- When a decision passes all three ADR tests, write the ADR. Where file 1 says "offer", the work mode decides who agrees.
- An ADR can point to the design spec instead of repeating it.
- A repo that still has `CONTEXT.md` uses it as its glossary until someone renames it to `GLOSSARY.md`. Do not start a second glossary file.

Where an upstream file names another skill, use `/home/myasonik/Workspace/absentee/skills/NAMES.md`.
