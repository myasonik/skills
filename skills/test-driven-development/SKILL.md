---
name: test-driven-development
description: Use when implementing any feature, bug fix, refactor, or behavior change, before writing implementation code, and whenever writing or changing a test.
---

# Test-driven development

## Read and follow

1. `/home/myasonik/Workspace/absentee/skills/vendor/superpowers/skills/test-driven-development/SKILL.md`, the whole file. This file wins on a conflict.
2. `/home/myasonik/Workspace/absentee/skills/vendor/superpowers/skills/test-driven-development/writing-good-tests.md`, the whole file.
3. `/home/myasonik/Workspace/absentee/skills/vendor/mattpocock-skills/skills/engineering/tdd/SKILL.md`, sections "Seams: where tests go" and "Anti-patterns", and the opening lines about the glossary and the ADRs. Skip its section "Rules of the loop"; file 1 covers it.
4. `/home/myasonik/Workspace/absentee/skills/vendor/mattpocock-skills/skills/engineering/tdd/mocking.md`, sections "When to Mock" and "Designing for Mockability".

Skip `/home/myasonik/Workspace/absentee/skills/vendor/mattpocock-skills/skills/engineering/tdd/tests.md`; file 1 covers it.

## Our changes

- Refactor is part of the loop. Refactor only on green, then run the suite again.
- Assert call counts, order, or arguments only on a double at a system boundary, where they are the contract. Never on our own modules.
- Before the first test, write the seams under test into the plan or the spec, each with one line: what it catches and what it misses. The work mode decides who confirms them.
- An exception to TDD (a throwaway prototype, generated code, config) is a gate step. The work mode decides who allows it. Record the reason.
- "Run the tests" means the repo's proof command (`npm test` and `npm run check`, or `bin/test`), not one file.
- If the repo has a mutation tool, run it on the changed files. Otherwise do the mental mutation check of file 2.
- The final report quotes the red failure line and the green suite result for each behavior.
- Write no test for prose, and no test that searches source text.

Where an upstream file names another skill, use `/home/myasonik/Workspace/absentee/skills/NAMES.md`.
