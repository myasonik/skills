---
name: prototype
description: Use when a design question needs running code to settle it, such as whether a logic or state model holds, or what a screen should look like.
---

# Prototype

## Read and follow

1. `/home/myasonik/Workspace/absentee/skills/vendor/mattpocock-skills/skills/engineering/prototype/SKILL.md`, the whole file.
2. `/home/myasonik/Workspace/absentee/skills/vendor/mattpocock-skills/skills/engineering/prototype/LOGIC.md`, for a logic prototype.
3. `/home/myasonik/Workspace/absentee/skills/vendor/mattpocock-skills/skills/engineering/prototype/UI.md`, for a UI prototype, sections "When this is the right shape", "Two sub-shapes: strongly prefer sub-shape A", "1. State the question and pick N", "2. Generate radically different variants", "6. Capture the answer and clean up", and "Anti-patterns". Skip "4. Build the floating switcher" and "5. Hand it over". From "3. Wire them together", keep only the `?variant=` search param.
4. `/home/myasonik/Workspace/absentee/skills/vendor/impeccable/skill/reference/shape.md`, sections "Round 1: purpose, people, and outcome", "Round 2: material, behavior, and boundaries", and "Phase 3: Write the brief", for a UI prototype. They hold the topics of the questions and the form of the brief.

## Our changes

Both kinds of prototype:

- Build a prototype only after a yes. The work mode decides who says it. In an absentee project, a UI prototype is part of the owner's UX approval, and a logic prototype needs no approval.
- Work in the T3 thread's worktree on a branch `prototype/<name>`, never in a live checkout. After the last screenshot, commit the prototype on that branch, push the branch, then check out the thread's branch again. Write the brief, the screenshots, and the verdict on the thread's branch only.
- Record the verdict in the design spec, not in an issue, with the prototype's branch and commit. With no design spec, the commit message of the record holds them.
- To keep prototype code is a new request. It goes back through the skill `brainstorming`.
- Show a logic prototype's HTML with T3 `html_render`.

A UI prototype follows these steps in order. Each `impeccable` command is `/home/myasonik/Workspace/absentee/skills/bin/impeccable`, run in the app's folder.

1. Read before you ask: the thread, the design spec, `PRODUCT.md`, `DESIGN.md`, the route's code, and the route's surface brief (`impeccable surface-brief read <route file>`).
2. Ask only the topics of file 4 that those sources leave open: three questions at most, in a plain reply, with no question tool. With no open topic, ask nothing.
3. Send the brief of file 4 in that same reply. Under its item for the selected direction, list what every layout keeps and what the layouts test. The yes to the brief is the yes to build.
4. Build three layouts on the `?variant=` param, inside the app's `DESIGN.md` and its dark palette. Build no switcher bar. Layout A is the familiar standard of the category. A layout that the owner asked to see takes the next place. For the places that are left, write one list of five to seven other structures, best fit first, and run `impeccable concept-seed --scope surface --mode operate --candidate-count <length of the list>`. Its DEALT INDICES, in their order, name the structures that take those places. Use no other part of its output. For a screen that is not a tool, the mode is `persuade`, `read`, or `experience`.
5. Show Playwright screenshots of each layout at phone (412×915) and desktop (1440×900) size, and of each state of the brief where the layouts differ. Name a layout by its structure. Never show how it was picked. Save the screenshots in `docs/mockups/<date>-<topic>/`.
6. After the verdict, write the brief and the owner's choice, in the owner's own words, into the route's surface brief (`impeccable surface-brief write <route file> <body file>`). The build then treats the layout as pinned, and asks no layout question again. The design spec gets the screenshot folder.
7. An app with no `DESIGN.md` has no visual direction for the layouts to stay inside. Before step 1, settle the direction with the skill `impeccable`. An agent with no such skill stops and says so.

Where an upstream file names another skill, use `/home/myasonik/Workspace/absentee/skills/NAMES.md`.
