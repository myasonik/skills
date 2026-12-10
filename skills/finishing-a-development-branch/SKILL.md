---
name: finishing-a-development-branch
description: Use when the work on a branch is done and must be merged, pushed, deployed, or put up as a pull request.
---

# Finishing a development branch

## Read and follow

1. `/home/myasonik/Workspace/absentee/skills/vendor/superpowers/skills/finishing-a-development-branch/SKILL.md`, sections "Step 1: Verify Tests", "Step 2: Detect Environment", "Step 3: Determine Base Branch", "If your human partner asks to discard the work", and "Common Rationalizations". Skip "Step 4: Present Options", "Step 5: Execute Choice", "Step 6: Cleanup Workspace", and "Quick Reference"; the work mode replaces them.
2. On a merge conflict: `/home/myasonik/Workspace/absentee/skills/vendor/mattpocock-skills/docs/engineering/resolving-merge-conflicts.md`, sections "Primary sources over ..." and "It's working if".

## Our changes

Before any merge or pull request of a branch that changes behavior (code, config, a script, a skill; not only docs), run the skill `requesting-code-review` on the whole branch. Skip it only when both seats of that skill already approved the current diff. If `git merge <base>` then needs a conflict fix, run the review again.

Finish by the work mode of the repo (`~/.codex/AGENTS.md`):

The base is the branch that Step 3 found: `main` in every absentee repo, `master` in camellia-fe and camellia-be.

- Absentee: in the worktree, run `git merge <base>`, then the proof command. Continue only if `git -C <main checkout> status --porcelain` prints nothing and that checkout is on `<base>`. Then run `git -C <main checkout> merge --ff-only <branch>`, push, deploy, and read the health output.
- High-touch: the same local merge. Push only after the owner says "push".
- Product (camellia): the repo's `AGENTS.md`, section "Pull requests". Write the title and the body with the skill `pr`.

Never remove the worktree or delete the branch of a T3 thread. The thread's next turn runs in that folder.

On a conflict: read each side's commits with `git log --oneline <base>...HEAD -- <file>`. Keep both intents. Where they clash, the goal of the merge decides, and you name what you dropped. Add no behavior that neither side had, except a migration renumbered to the next free number. Run the checks, then commit.

Where an upstream file names another skill, use `/home/myasonik/Workspace/absentee/skills/NAMES.md`.
