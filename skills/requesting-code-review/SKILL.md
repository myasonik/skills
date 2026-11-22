---
name: requesting-code-review
description: Use when work is ready for review before a merge or a pull request, at the final review of a plan, or when the user says "sol loop".
---

# Requesting code review

A review has two seats. Seat A is an Opus subagent. Seat B is the Codex Sol loop.

## Read and follow

1. `/home/myasonik/Workspace/absentee/skills/vendor/superpowers/skills/requesting-code-review/SKILL.md`, sections "When to Request Review", "Common Rationalizations", and "Red Flags". Skip section "Example"; it uses `HEAD~1`.
2. `/home/myasonik/Workspace/absentee/skills/vendor/superpowers/skills/requesting-code-review/code-reviewer.md`, the whole file. It is the brief for seat A.
3. `/home/myasonik/Workspace/absentee/skills/vendor/mattpocock-skills/skills/engineering/code-review/SKILL.md`, sections "2. Identify the spec source" and "3. Identify the standards sources". Put what they find into each seat's brief. Skip the rest of the file.
4. `/home/myasonik/Workspace/absentee/skills/vendor/tstack/skills/sol-loop/SKILL.md`, the whole file. It is seat B.

## Our changes

- The repo's `AGENTS.md` wins on who decides.
- The base is the merge base from sol-loop section "1. Scope". Never use `HEAD~1`.
- Before any seat, run the proof command. Send no red code.
- Severity: Critical = blocker, Important = should, Minor = nit. A security, data-loss, auth, or state finding on any path is a blocker. Every other rare path is a nit.
- Every review runs seat A, then seat B, in every work mode (the owner, 2026-11-21: "Always run this way"). B gives the final verdict. Fix A's findings before B starts, so B reviews the fixed diff.
- A repo whose `AGENTS.md` names its own review seats wins. camellia runs only `sol-loop` (the owner's decision of 2026-11-13).
- If no route runs Sol, say so in the report. A's review alone is not approval.
- "sol loop" from the user runs only seat B.
- Answer the findings with the skill `receiving-code-review`.
- Where an upstream file says "the user decides" or "stop and ask", the work mode decides. When the agent decides, it writes "Ruling:" and the reason in the ledger, then continues.
- In an absentee project, a declined nit that is worth doing goes to `PLANNED.md`.
- Push follows the work mode, not sol-loop section "5. Stop and ship".

Where an upstream file names another skill, use `/home/myasonik/Workspace/absentee/skills/NAMES.md`.
