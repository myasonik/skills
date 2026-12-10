---
name: brainstorming
description: Use when you are about to build, change, or plan anything that is not trivial, or when someone asks to brainstorm, grill, stress-test, or spec an idea.
---

# Brainstorming

## Read and follow

1. `/home/myasonik/Workspace/absentee/skills/vendor/superpowers/skills/brainstorming/SKILL.md`, every section except "Visual Companion". This file is the process.
2. `/home/myasonik/Workspace/absentee/skills/vendor/superpowers/skills/brainstorming/builder-check-prompt.md`, for the builder check.
3. `/home/myasonik/Workspace/absentee/skills/vendor/mattpocock-skills/skills/productivity/grilling/SKILL.md`, the whole file. It shapes the questions after the approaches are on the table.
4. `/home/myasonik/Workspace/absentee/skills/vendor/mattpocock-skills/skills/engineering/to-spec/SKILL.md`, sections "Testing Decisions" and "Out of Scope". Add them to the design doc.
5. `/home/myasonik/Workspace/absentee/skills/vendor/impeccable/skill/reference/shape.md`, sections "Round 1: purpose, people, and outcome" and "Round 2: material, behavior, and boundaries", for a change that adds or reshapes a screen. Their topics join the grilling rounds.

## Our changes

- Ask questions in a plain reply, never with a question tool. In T3 Code the owner does not see text that comes before a question tool.
- The work mode decides which steps go to the owner. Answer the rest yourself, and mark each one in the doc as your call.
- Until you know why the owner wants the change, ask one open question at a time (file 1).
- After "Lay out the approaches", ask in grilling rounds (file 3): every open decision at once, numbered, each with your recommended answer, so that "yes" accepts them all.
- Look up every fact yourself, with a subagent when the search is wide. Never ask the owner for a fact that the code or the docs hold.
- The design doc names the test seams (the highest seam that exists, and as few seams as possible) and what proves each behavior by machine: a test, a type, a lint rule, or a schema.
- For a change that adds or reshapes a screen, ask each topic of file 5 that the thread, `PRODUCT.md`, `DESIGN.md`, and the code leave open: the content with its smallest and largest amounts, the states, and what must stay as it is. The design doc holds the answers under one heading for each screen.
- Show a mockup with T3 `html_render`, with a new file name each time, or with a Playwright screenshot. Do not start the visual companion server: the owner's phone cannot reach it.
- A mockup shows the one layout that you chose, for a yes or a correction. When two or more layouts compete, or the answer needs a real interaction, use the skill `prototype`. Give it the answers so far as settled facts, and put its verdict in the design doc.
- A new app with a UI has no `PRODUCT.md` and no visual direction. After the design approval and before `writing-plans`, run `init` and then the direction round of the skill `impeccable`. Give it the design doc as settled facts, so that it asks only what the doc leaves open. `DESIGN.md` comes at the end of the first build, as that skill says.
- When terms or a hard-to-reverse decision come up, use the skill `domain-modeling`. When a question needs running code, use the skill `prototype`.
- Do not publish the spec to an issue tracker, and write no user-story list.
- After the approval, use the skill `writing-plans`.

Where an upstream file names another skill, use `/home/myasonik/Workspace/absentee/skills/NAMES.md`.
