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
- A branch that adds or reshapes a screen: before seat A, run `audit` of the skill `impeccable` on that screen. Fix its P0 and P1 findings; a P2 or P3 finding is a nit. A fix that changes the approved UX is a UX question, and the work mode decides who answers it. An agent with no impeccable skill runs only the detector of the skill `verification-before-completion`, and says so in the report.
- Severity: Critical = blocker, Important = should, Minor = nit. A security, data-loss, auth, or state finding on any path is a blocker. Every other rare path is a nit.
- Every review runs seat A, then seat B, in every work mode (the owner, 2026-11-21: "Always run this way"). B gives the final verdict. Fix A's findings before B starts, so B reviews the fixed diff.
- If no route runs Sol, say so in the report. A's review alone is not approval.
- "sol loop" from the user runs only seat B.
- Seat B runs at effort high: every Sol reviewer, every round, every work mode, "sol loop" too (the owner, 2026-12-04: "Make sure sol reviews always run in high effort"). Pass `target.options` `{ reasoningEffort: 'high' }` to each `delegate_task` of sol-loop sections "2. Start Sol" and "4. Next round". Without it, the child gets the model's default: `gpt-6.1-sol` ran at `low` on 2026-12-04. Outside T3, set high on the route you use; if it cannot set an effort, say so in the ledger and the report.
- Record the effort in the ledger from the `options` that `delegate_task` returns. They count as verified for sol-loop's `on <effort>`: on 2026-12-04 the child's Codex session file showed the effort that `options` named.
- Add one line to seat B's round 1 brief: "In this repo, each fix to code gets one test that fails without it, and a fix to prose gets none. Do not flag such a test as low-value, and ask for no test of prose."
- Answer the findings with the skill `receiving-code-review`.
- Where an upstream file says "the user decides" or "stop and ask", the work mode decides. When the agent decides, it writes "Ruling:" and the reason in the ledger, then continues.
- In an absentee project, a declined nit that is worth doing goes to `PLANNED.md`.
- Push follows the work mode, not sol-loop section "5. Stop and ship".

Where an upstream file names another skill, use `/home/myasonik/Workspace/absentee/skills/NAMES.md`.
