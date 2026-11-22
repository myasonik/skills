---
name: writing-for-agents
description: Use when you create or edit a skill, an AGENTS.md, a CLAUDE.md, or any document that an agent reaches through a pointer.
---

# Writing for agents

## Read and follow

1. `/home/myasonik/Workspace/absentee/skills/vendor/mattpocock-skills/skills/productivity/writing-for-agents/SKILL.md`, the whole file. It wins on structure and on descriptions.
2. `/home/myasonik/Workspace/absentee/skills/vendor/mattpocock-skills/skills/productivity/writing-for-agents/SKILL-MECHANICS.md`, sections "Invocation", "Splitting by invocation", and "Router skills".
3. `/home/myasonik/Workspace/absentee/skills/vendor/superpowers/skills/writing-skills/SKILL.md`, sections "Writing SKILL.md", "Match the Form to the Failure", "Testing All Skill Types", "RED-GREEN-REFACTOR for Skills", "Micro-Test Wording Before Full Scenarios", and "File Organization". Skip "The Iron Law (Same as TDD)", "STOP: Before Moving to Next Skill", and "Skill Creation Checklist (TDD Adapted)".
4. `/home/myasonik/Workspace/absentee/skills/vendor/superpowers/skills/writing-skills/references/discovery.md`, sections "1. Rich Description Field" and "5. Cross-Referencing Other Skills".
5. `/home/myasonik/Workspace/absentee/skills/vendor/superpowers/skills/writing-skills/references/testing-skills-with-subagents.md`, sections "Writing Pressure Scenarios" and "Pressure Types".
6. For a rule against a discipline failure only: `/home/myasonik/Workspace/absentee/skills/vendor/superpowers/skills/writing-skills/references/bulletproofing.md`.

## Our changes

- A skill in `/home/myasonik/Workspace/absentee/skills` is an overlay. It names an upstream file and its exact headings, then lists only our changes. Never copy upstream text. The repo's `README.md` holds the format, and `bin/test` checks it.
- A skill that upstream calls by name keeps that name.
- A description starts "Use when" and holds only triggers, one per branch, with no workflow.
- A rule goes where "Where a rule goes" in `~/.codex/AGENTS.md` says, in the owner's voice.
- An edit that changes only pointers needs only `bin/test`. New wording that shapes behavior gets a micro-test: a control with no guidance, and 5 or more runs. A discipline rule also gets a baseline pressure scenario.
- A skill that only the user starts sets `disable-model-invocation: true`.

Where an upstream file names another skill, use `/home/myasonik/Workspace/absentee/skills/NAMES.md`.
