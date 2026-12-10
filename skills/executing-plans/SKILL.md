---
name: executing-plans
description: Use when you carry out a written implementation plan, with subagents or inline.
---

# Executing plans

## Read and follow

1. With a subagent tool: `/home/myasonik/Workspace/absentee/skills/vendor/superpowers/skills/subagent-driven-development/SKILL.md`, the whole file, and each file in `/home/myasonik/Workspace/absentee/skills/vendor/superpowers/skills/subagent-driven-development/references` that it links.
2. With no subagent tool, or when the inline method was chosen: `/home/myasonik/Workspace/absentee/skills/vendor/superpowers/skills/executing-plans/SKILL.md`, the whole file.

## Our changes

- Run the upstream scripts from the vendor folder by absolute path, for example `/home/myasonik/Workspace/absentee/skills/vendor/superpowers/skills/subagent-driven-development/scripts/task-brief`. Never copy them.
- The worktree is the T3 thread's worktree. Never remove it.
- Dispatch with the Claude Agent tool and an explicit `model`: an implementer and a task reviewer get `sonnet` or better, and seat A of the final review gets `opus`. For a Codex worker, use T3 `delegate_task` with `reasoningEffort` high. When a subagent cannot be resumed, use the fresh-implementer fallback in `fix-loop.md`.
- Skip the cost-saving model downgrades of "Model Selection" in file 1. The owner does not change how work runs because of plan limits.
- A task that adds or changes a screen: its implementer brief names the skill `impeccable`, the route, and the design doc. The brief says that the design doc and the route's surface brief are settled, and that a question they leave open comes back to you, not to the owner. A Codex worker has no such skill, so a screen task goes to a Claude implementer.
- Every implementer brief names the skills `test-driven-development` and `verification-before-completion`, and the repo's proof command.
- A ruling that the repo's `AGENTS.md` keeps for the owner is one more reason to stop.
- The final review is the skill `requesting-code-review` on the whole branch: both seats, with `code-reviewer.md` as seat A's brief. Also run the proof command and paste its result into the ledger.
- At the end, list "Rulings I made" in the final reply, then use the skill `finishing-a-development-branch`.

Where an upstream file names another skill, use `/home/myasonik/Workspace/absentee/skills/NAMES.md`.
