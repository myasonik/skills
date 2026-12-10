---
name: verification-before-completion
description: Use when you are about to claim that work is done, fixed, passing, or deployed, and before a commit, a pull request, or a merge.
---

# Verification before completion

## Read and follow

1. `/home/myasonik/Workspace/absentee/skills/vendor/superpowers/skills/verification-before-completion/SKILL.md`, the whole file.

## Our changes

- Evidence is fresh output of the project's proof command from this turn, not a run that you remember.
- Quote the command, its exit code, and its failure count in the reply.
- A deploy counts as done only after the health checks pass after the activation.
- A UI change needs a Playwright screenshot that you looked at. Green tests with mocks do not prove the UX.
- A UI change also needs a clean run of impeccable's detector on the changed UI files: `/home/myasonik/Workspace/absentee/skills/bin/impeccable detect --json <files>`, from the repo's root, the folder that holds `PRODUCT.md`. `[]` means clean. Fix each finding. For a finding that is wrong, quote it in the reply with the reason.

Where an upstream file names another skill, use `/home/myasonik/Workspace/absentee/skills/NAMES.md`.
