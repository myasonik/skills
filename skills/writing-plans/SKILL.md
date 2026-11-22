---
name: writing-plans
description: Use when a spec or the requirements for a change with several steps exist, before you touch code.
---

# Writing plans

## Read and follow

1. `/home/myasonik/Workspace/absentee/skills/vendor/superpowers/skills/writing-plans/SKILL.md`, the whole file. It wins on a conflict.
2. `/home/myasonik/Workspace/absentee/skills/vendor/mattpocock-skills/skills/engineering/to-tickets/SKILL.md`, section "3. Draft vertical slices" with its block "<vertical-slice-rules>" and its paragraph on wide refactors. Skip the rest of the file.

## Our changes

- The workspace is the T3 thread's worktree. Do not make another one; skip every step about `using-git-worktrees`.
- Save the plan in the worktree, in `docs/superpowers/plans/`, and commit it on the branch.
- Order the tasks as vertical slices where you can. Sequence a wide refactor as expand, migrate, contract. Task size still follows "Task Right-Sizing" of file 1.
- "Global Constraints" always names the repo's proof command, and the last task runs it.
- At the handoff, recommend the subagent method whenever a subagent tool exists. Both methods use the skill `executing-plans`.
- In the plan header and the handoff, name our skill `executing-plans`. Never write the upstream names `superpowers:subagent-driven-development` or `superpowers:executing-plans` into a plan.

Where an upstream file names another skill, use `/home/myasonik/Workspace/absentee/skills/NAMES.md`.
