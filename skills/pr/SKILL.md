---
name: pr
description: Use when you write the title or the body of a pull request.
---

# Pull request text

## Read and follow

1. `/home/myasonik/Workspace/absentee/skills/vendor/mattpocock-skills/skills/engineering/pr/SKILL.md`, the whole file.
2. `/home/myasonik/Workspace/absentee/skills/vendor/tstack/skills/file-pr/SKILL.md`, for the title and the checks before you open the pull request. Skip its paragraph that ends the description with the model name and harness.

## Our changes

- Run `gh pr list --head <branch>` first. Update an open pull request instead of opening a second one.
- The title follows the repo's convention and says why the change matters.
- The summary opens with the problem in one sentence.
- Evidence is pasted command output or a screenshot.
- Search the title and the body for secrets before you send them.
- End the body with the attribution lines that the harness gives. When seat B of the skill `requesting-code-review` approved the branch, its line "Reviewed with sol-loop: ..." goes directly above them. With no approval, write no such line.
- The repo's `AGENTS.md` decides draft or ready.

Where an upstream file names another skill, use `/home/myasonik/Workspace/absentee/skills/NAMES.md`.
