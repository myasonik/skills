---
name: prototype
description: Use when a design question needs running code to settle it, such as whether a logic or state model holds, or what a screen should look like.
---

# Prototype

## Read and follow

1. `/home/myasonik/Workspace/absentee/skills/vendor/mattpocock-skills/skills/engineering/prototype/SKILL.md`, the whole file.
2. `/home/myasonik/Workspace/absentee/skills/vendor/mattpocock-skills/skills/engineering/prototype/LOGIC.md`, for a logic prototype.
3. `/home/myasonik/Workspace/absentee/skills/vendor/mattpocock-skills/skills/engineering/prototype/UI.md`, for a UI prototype, sections "When this is the right shape", "Two sub-shapes: strongly prefer sub-shape A", "1. State the question and pick N", "2. Generate radically different variants", and "Anti-patterns". Skip "4. Build the floating switcher", "5. Hand it over", and "6. Capture the answer and clean up". From "3. Wire them together", keep only the `?variant=` search param.
4. `/home/myasonik/Workspace/absentee/skills/vendor/impeccable/skill/reference/shape.md`, sections "Round 1: purpose, people, and outcome", "Round 2: material, behavior, and boundaries", and "Phase 3: Write the brief", for a UI prototype. They hold the topics of the questions and the form of the brief.

## Our changes

Both kinds of prototype:

- Build a prototype only after a yes. The work mode decides who says it. In an absentee project, a UI prototype is part of the owner's UX approval, and a logic prototype needs no approval.
- Work in the T3 thread's worktree on a branch `prototype/<name>`, never in a live checkout. While that branch is checked out, keep screenshots and notes outside the repo. A change that the owner asks for goes on the same branch.
- After the verdict, commit the prototype's code on that branch, and push the branch if the work mode allows a push. Then check out the thread's branch. Write the record there only.
- The verdict is a decision, not code. Fold no prototype code into the thread's branch: the build comes later, from the plan. To keep prototype code is a new request, and it goes back through the skill `brainstorming`.
- Record the verdict in the design spec, not in an issue, with the prototype's branch and commit. With no design spec, the commit message of the record holds them.
- Show a logic prototype's HTML with T3 `html_render`.

A UI prototype follows these steps in order. Each `impeccable` command is `/home/myasonik/Workspace/absentee/skills/bin/impeccable`. Run it from the repo's root, the folder that holds `PRODUCT.md`, and name a route file by its path from that root.

1. Check the ground. The layouts need a `PRODUCT.md` and a visual direction: a `DESIGN.md`, or a direction contract in a surface brief. If either is absent, settle it first with the skill `impeccable`. An agent with no such skill stops and says so.
2. Read before you ask: the thread, the design spec, `PRODUCT.md`, `DESIGN.md`, the route's code, and the route's surface brief (`impeccable surface-brief read <route file>`).
3. Ask only the topics of file 4 that those sources leave open: three questions at most, in a plain reply, with no question tool. Give each question the answer that you assume, so that a yes accepts it. With no open topic, ask nothing.
4. Send the brief of file 4 in that same reply. Under its item for the selected direction, list what every layout keeps and what the layouts test. The yes to the brief is the yes to build.
5. Build three layouts on the `?variant=` param, inside the app's visual direction and its dark palette. Build no switcher bar. Layout A is the familiar standard of the category. A layout that the owner asked to see takes the next place. If places are left, write one list of five to seven other structures, best fit first, and run `impeccable concept-seed --scope surface --mode <mode> --candidate-count <length of the list>`. Its DEALT INDICES, in their order, name the structures that take those places. Use no other part of its output. The mode is the visitor mode of the surface brief; with no brief, it is `operate` for a tool screen, or else `persuade`, `read`, or `experience`.
6. Show Playwright screenshots of each layout at phone (412×915) and desktop (1440×900) size, and of each state of the brief where the layouts differ. Name a layout by its structure. Never show how it was picked.
7. After the verdict, on the thread's branch: copy the screenshots to `docs/mockups/<date>-<topic>/`. Write the route's surface brief with `impeccable surface-brief write <route file> <body file>`. The command replaces the whole body, so start from the body that step 2 read and keep its sections. Add the brief, and a section "Chosen layout" with the layouts that you showed and the owner's choice in the owner's own words. The build then treats the layout as pinned, and asks no layout question again. The design spec gets the screenshot folder.

Where an upstream file names another skill, use `/home/myasonik/Workspace/absentee/skills/NAMES.md`.
