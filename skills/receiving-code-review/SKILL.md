---
name: receiving-code-review
description: Use when review findings arrive from Opus, Codex Sol, a person, or a pull request comment, before you change code because of them.
---

# Receiving code review

## Read and follow

1. `/home/myasonik/Workspace/absentee/skills/vendor/superpowers/skills/receiving-code-review/SKILL.md`, the whole file.
2. `/home/myasonik/Workspace/absentee/skills/vendor/tstack/skills/sol-loop/SKILL.md`, section "3. Answer findings".

## Our changes

- Feedback from the owner follows "From your human partner". Opus, Sol, and pull request bots follow "From External Reviewers".
- If you cannot check a finding, or it conflicts with an earlier decision: in an absentee project or on a technical question in a Product repo, check it yourself or rule and record the ruling. In a high-touch repo, ask the owner.
- Disagree only with evidence: `file:line`, a test, or command output.
- Fix with the smallest change. Each fix gets one test that fails without it. This rule wins over the rule in sol-loop section "3. Answer findings" that keeps a test only when it clears the repo's testing bar. After the fixes, check the diff size again.
- Never agree only to end a review loop.

Where an upstream file names another skill, use `/home/myasonik/Workspace/absentee/skills/NAMES.md`.
