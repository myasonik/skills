---
name: prototype
description: Use when a design question needs running code to settle it, such as whether a logic or state model holds, or what a screen should look like.
---

# Prototype

## Read and follow

1. `/home/myasonik/Workspace/absentee/skills/vendor/mattpocock-skills/skills/engineering/prototype/SKILL.md`, the whole file.
2. `/home/myasonik/Workspace/absentee/skills/vendor/mattpocock-skills/skills/engineering/prototype/LOGIC.md`, for a logic prototype.
3. `/home/myasonik/Workspace/absentee/skills/vendor/mattpocock-skills/skills/engineering/prototype/UI.md`, for a UI prototype.

## Our changes

- Build a prototype only after a yes. The work mode decides who says it. In an absentee project, a UI prototype is part of the owner's UX approval, and a logic prototype needs no approval.
- To keep prototype code is a new request. It goes back through the skill `brainstorming`.
- Work in the T3 thread's worktree on a branch `prototype/<name>`, never in a live checkout.
- Show a logic prototype's HTML with T3 `html_render`. Show UI variants with Playwright screenshots at phone and desktop size.
- Use the app's dark palette. The owner's apps have no light theme.
- Record the verdict in the design spec, not in an issue.

Where an upstream file names another skill, use `/home/myasonik/Workspace/absentee/skills/NAMES.md`.
