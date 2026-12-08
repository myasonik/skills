---
name: prototype
description: Use when a design question needs running code to settle it, such as whether a logic or state model holds, or what a screen should look like.
---

# Prototype

## Read and follow

1. `/home/myasonik/Workspace/absentee/skills/vendor/mattpocock-skills/skills/engineering/prototype/SKILL.md`, the whole file.
2. `/home/myasonik/Workspace/absentee/skills/vendor/mattpocock-skills/skills/engineering/prototype/LOGIC.md`, for a logic prototype.
3. `/home/myasonik/Workspace/absentee/skills/vendor/mattpocock-skills/skills/engineering/prototype/UI.md`, for a UI prototype.
4. `/home/myasonik/Workspace/absentee/skills/vendor/impeccable/skill/reference/shape.md`, sections "Phase 1: Discovery interview", "Phase 3: Write the brief", and "Confirm and stop", for a UI prototype, before UI.md.

## Our changes

- A UI prototype starts with impeccable's shape interview and brief. Skip its "Phase 2: Resolve the design direction": the variants answer that question, inside the app's `DESIGN.md`.
- The confirmed brief is the yes to a UI prototype. "Confirm and stop" ends the shape step only: after the yes, build the variants of UI.md. Each variant meets the brief, and the variants differ in structure.
- Build a prototype only after a yes. The work mode decides who says it. In an absentee project, a UI prototype is part of the owner's UX approval, and a logic prototype needs no approval.
- To keep prototype code is a new request. It goes back through the skill `brainstorming`.
- Work in the T3 thread's worktree on a branch `prototype/<name>`, never in a live checkout.
- Show a logic prototype's HTML with T3 `html_render`. Show UI variants with Playwright screenshots at phone and desktop size.
- Use the app's dark palette. The owner's apps have no light theme.
- Record the brief and the verdict in the design spec, not in an issue.

Where an upstream file names another skill, use `/home/myasonik/Workspace/absentee/skills/NAMES.md`.
