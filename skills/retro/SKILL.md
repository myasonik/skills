---
name: retro
description: Use when the user asks for a retrospective on a session or a piece of work.
disable-model-invocation: true
---

# Retro

## Read and follow

1. `/home/myasonik/Workspace/absentee/skills/vendor/mattpocock-skills/skills/engineering/retro/SKILL.md`, the whole file.

## Our changes

- Every finding cites `path:line` or a transcript line.
- A missing pre-commit hook or CI job is not a finding: the agent runs the repo's proof command before each commit. A check that the proof command leaves out is still a finding.
- A mistake that a tool can catch becomes a check: a test, a lint rule, a `check` rule, or a hook. Prose is the last resort.
- A lesson goes where "Where a rule goes" in `~/.codex/AGENTS.md` says.

Where an upstream file names another skill, use `/home/myasonik/Workspace/absentee/skills/NAMES.md`.
