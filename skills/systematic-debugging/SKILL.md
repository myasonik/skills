---
name: systematic-debugging
description: Use when you meet any bug, test or build failure, flaky test, performance regression, or unexpected behavior, before you propose a fix.
---

# Systematic debugging

## Read and follow

1. `/home/myasonik/Workspace/absentee/skills/vendor/mattpocock-skills/skills/engineering/diagnosing-bugs/SKILL.md`, the whole file. Its phases are the process, and it wins on a conflict.
2. `/home/myasonik/Workspace/absentee/skills/vendor/superpowers/skills/systematic-debugging/SKILL.md`, sections "The Iron Law", "Phase 1: Root Cause Investigation", "Phase 2: Pattern Analysis", "Red Flags - STOP and Follow Process", "your human partner's Signals You're Doing It Wrong", "Common Rationalizations", and "When Process Reveals ..." (that heading ends with a quoted phrase). Skip "Phase 3: Hypothesis and Testing" and "Quick Reference"; file 1 replaces them. From "Phase 4: Implementation", follow only the rule to stop after three failed fixes.
3. When the case fits: `/home/myasonik/Workspace/absentee/skills/vendor/superpowers/skills/systematic-debugging/root-cause-tracing.md` for an error deep in a call stack, `/home/myasonik/Workspace/absentee/skills/vendor/superpowers/skills/systematic-debugging/condition-based-waiting.md` for timing and flaky failures, and `/home/myasonik/Workspace/absentee/skills/vendor/superpowers/skills/systematic-debugging/find-polluter.sh` for test pollution.

## Our changes

- A small bug also gets the process. Its loop can be one failing test.
- Write 3 to 5 ranked hypotheses that a test can prove wrong. Test one at a time.
- Show the ranked list only when someone is in the thread, and never wait for an answer. An unattended run skips it.
- If no loop is possible, list what you tried and ask for access, an artifact, or permission to instrument. An unattended run ends with "Result: blocked" and that list. Never guess a fix.
- The owner cannot type into your shell. Reproduce a UI bug with a headless Playwright script first. Otherwise copy `/home/myasonik/Workspace/absentee/skills/vendor/mattpocock-skills/skills/engineering/diagnosing-bugs/scripts/hitl-loop.template.sh`, ask the owner to run it, and read the pasted lines.
- Write the regression test before the fix, with the skill `test-driven-development`. If no correct seam exists, record that in the project's list of deferred work and in the commit message.
- After three failed fixes, stop and decide whether the design is wrong before fix four. The work mode decides who makes that call.
- Guard the boundary of the root cause with a check that a tool runs: a type, a schema, a lint rule, or a test. Add runtime checks at more layers only where no tool can check (this replaces `defense-in-depth.md`).
- Before you claim a fix, use the skill `verification-before-completion`, remove every tagged debug line, and put the confirmed hypothesis in the commit message.

Where an upstream file names another skill, use `/home/myasonik/Workspace/absentee/skills/NAMES.md`.
