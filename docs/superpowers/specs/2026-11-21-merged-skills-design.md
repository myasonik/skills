# One skill set from superpowers, mattpocock-skills, and sol-loop

Date: 2026-11-21. Status: approved by Claude (absentee rules: technical design).

## Intent

The owner asked on 2026-11-21:

> I think we should remove the superpower and matt pocock plugins and rewrite the skills to merge the best from both as well as this sol loop skill for code review: https://github.com/t3dotgg/tstack/blob/main/skills/sol-loop/SKILL.md
>
> For the skill rewrite, whenever we want to reference something specific from either set of skills, we should reference the skill directly (either copied locally or on a remote) so that the reference can stay up to date. A maintenance job should ensure that the skills stay up to date and that the references continue to make sense.

Why: the two plugins overlap (TDD, debugging, review, design, plans). Claude Code 2.1.323 cannot hide one plugin skill, so both copies load in every session. The two sets also disagree in places, and nothing decides which one wins.

## Goals

- One skill per job. Each skill names which upstream text wins on a conflict.
- Upstream text stays the source. Our skill holds only our changes, so an upstream fix reaches us at the next update.
- A test fails when a referenced upstream file or section disappears, and when upstream adds a skill that we did not triage.
- The monthly maintenance job updates the upstream copy, reads its diff, fixes our skills, and pushes.
- Claude Code and Codex load the same skills.

## Non-goals

- No rewrite of upstream text in our own words. A skill that copies upstream text goes stale.
- No rename of the `docs/superpowers/` folder in any repo. `check` requires it, and it is only a folder name.
- No edit of the Product repo camellia or the high-touch repos. Their old names keep working through the name rule below.

## Anti-goals

- A skill that reads well but sends the agent to a file or a section that no longer exists.
- Two skills that both fire for one task.

## Approaches

1. **Committed copy of upstream (chosen).** `vendor/` holds the upstream skill folders at a pinned release. Our skills name files under `vendor/` by absolute path. A test checks every path and heading. Each update is a commit, so the monthly job reads a plain `git diff`. Codex's sandbox and offline runs read the files.
2. **Links to GitHub.** Our skills name `https://github.com/.../blob/<sha>/...`. Each use needs the network and a fetch tool. A link to `main` changes under the skill with no review, and a link to a sha needs the same update job as approach 1.
3. **Keep the plugins installed but turned off, and point at the plugin cache.** The cache path holds the version number, so every update breaks every reference. The owner asked to remove the plugins.

## Design

### Repo

`/home/myasonik/Workspace/absentee/skills`, private `github.com/myasonik/skills`, an absentee project.

| Path | What it holds |
| --- | --- |
| `skills/<name>/SKILL.md` | Our skills. |
| `vendor/<source>/` | The copy of upstream. Never edit it by hand. |
| `vendor/sources.json` | Each source: repo, how it is tracked (newest release tag, or a branch), the commit, and the paths that `bin/update-vendor` copies. |
| `NAMES.md` | Maps every upstream skill name to our skill, or to "dropped". |
| `bin/update-vendor` | Fetches each source, replaces its folder in `vendor/`, writes the commit into `sources.json`, and prints the changed files. |
| `bin/install` | Links each `skills/<name>` into `~/.claude/skills/` and `~/.codex/skills/`. It removes a link into this repo whose skill no longer exists. |
| `bin/test` | The proof command (below). |

Sources:

| Source | Repo | Tracks |
| --- | --- | --- |
| `superpowers` | `obra/superpowers` | newest release tag (v7.0.2) |
| `mattpocock-skills` | `mattpocock/skills` | newest release tag (v1.3.2) |
| `tstack` | `t3dotgg/tstack` | branch `main` (no tags) |

### Skill format

Each of our skills:

1. Frontmatter `name` and a `description` that starts "Use when".
2. "Read and follow", a list of upstream files by absolute path. A list item can limit the file to sections by exact heading text: `` `…/SKILL.md`, sections "Seams: where tests go" and "Anti-patterns" ``. Another item can skip sections: `skip section "Rules of the loop"`.
3. "Our changes": which source wins on each conflict, and our additions. Short.
4. The fixed last line: "Where an upstream file names another skill, use `/home/myasonik/Workspace/absentee/skills/NAMES.md`."

Our skill keeps the upstream name of its base skill. So `superpowers:test-driven-development` becomes `test-driven-development`. Old references in camellia, in specs, and in plans still resolve: the global `AGENTS.md` says that a `superpowers:` or `mattpocock-skills:` prefix means our skill of the same name, or the one that `NAMES.md` gives.

### `bin/test`

Python `unittest`, no network. It fails when:

- a skill has no `name` or `description`, or the `name` differs from its folder;
- two skills share a name, or a name collides with a Claude Code built-in skill (`code-review`, `simplify`, `init`, `security-review`, `loop`, `schedule`, `run`);
- a path under `vendor/` that a skill names does not exist;
- a section that a skill names is not a heading in that file;
- an upstream `SKILL.md` under `vendor/` has no row in `NAMES.md`, or a row names a skill that does not exist;
- a skill lacks the fixed last line;
- `vendor/sources.json` names a commit, and a source folder is missing.

`bin/test --refs` prints which of our skills read each upstream file. The monthly job uses it to find the skills that an upstream change touches.

### Session start

The superpowers plugin injected `using-superpowers` at every Claude Code start. We add no hook and no rule in its place. Both harnesses list each skill's description and start a matching skill by themselves. On 2026-11-21 the owner called a rule that repeats this behavior an anti-pattern. `~/.codex/AGENTS.md` keeps one fact: where the set lives. On 2026-11-21 every repo got the new names, so no rule maps old names outside `vendor/`; each skill's last line covers the upstream text. Unverified: whether skill use drops without the forceful reminder. The fix for a skill that does not fire is its description.

### Maintenance

A new step in `maintenance/monthly.md`:

1. Run `bin/update-vendor` in a worktree branch of this repo.
2. If nothing changed, stop.
3. Read `git diff -- vendor/`. With `bin/test --refs`, find each of our skills that reads a changed file. Make sure that its changes still fit the new text. Fix the skill when they do not.
4. Give each new upstream skill a row in `NAMES.md`: a home in one of our skills, or "dropped" with a reason.
5. Run `bin/test`. Merge, push, and run `bin/install`.

`check` reports an ERROR when a skill link in `~/.claude/skills` or `~/.codex/skills` is broken, and when the superpowers or mattpocock-skills plugin is installed again.

### Consumers to update

- `/home/myasonik/Workspace/absentee/AGENTS.md`: the gates table and the maintenance table use our names.
- `maintenance/quarterly.md`, `maintenance/planned.md`, `maintenance/monthly.md`.
- `bin/maintenance`: `superpowers_skill()` names our skill's `SKILL.md` in this repo, for Codex fix threads.
- `tests/test_maintenance.py`.
- `ModelsApp/AGENTS.md`: the wayfinder line.
- `~/.codex/AGENTS.md`: the high-touch skill line, the name rule, and the skill rule for Codex.
- `~/Workspace/fleet/AGENTS.md`: a record of the change.
- `~/.claude/skills/sol-loop`: replaced by our link.

### Rollout

1. Build the repo, run `bin/test`, and run `bin/install`.
2. Check that a fresh `claude -p` and a fresh `codex exec` list our skills.
3. Add the section "Skills" to `~/.codex/AGENTS.md` (two facts: location and old names).
4. Uninstall both plugins.
5. Update the consumers, run `check` and the absentee tests.

Rollback: `claude plugin install superpowers@claude-plugins-official mattpocock-skills@claude-plugins-official`.

## The skills

Seven readers compared the sources area by area on 2026-11-21. Each skill's "Our changes" records the winner of each conflict. `NAMES.md` gives the reason for each dropped upstream skill.

| Our skill | Base (wins on a conflict) | Also reads |
| --- | --- | --- |
| `brainstorming` | superpowers brainstorming | mattpocock grilling; to-spec "Testing Decisions" and "Out of Scope" |
| `domain-modeling` | mattpocock domain-modeling | |
| `prototype` | mattpocock prototype | |
| `wait-what` | mattpocock wait-what (user only) | |
| `writing-plans` | superpowers writing-plans | mattpocock to-tickets vertical slices |
| `executing-plans` | superpowers subagent-driven-development, or executing-plans inline | |
| `wayfinder` | mattpocock wayfinder (user only) | to-tickets issue template |
| `test-driven-development` | superpowers test-driven-development | mattpocock tdd seams, anti-patterns, mocking |
| `systematic-debugging` | mattpocock diagnosing-bugs | superpowers systematic-debugging guardrails |
| `requesting-code-review` | superpowers requesting-code-review (seat A) and tstack sol-loop (seat B) | mattpocock code-review spec and standards sources |
| `receiving-code-review` | superpowers receiving-code-review | sol-loop "3. Answer findings" |
| `verification-before-completion` | superpowers verification-before-completion | |
| `finishing-a-development-branch` | the work mode | superpowers finishing steps 1 to 3; mattpocock merge-conflict doc |
| `pr` | mattpocock pr | tstack file-pr |
| `writing-for-agents` | mattpocock writing-for-agents | superpowers writing-skills testing |
| `codebase-design` | mattpocock codebase-design | |
| `improve-codebase-architecture` | mattpocock improve-codebase-architecture | |
| `research` | mattpocock research | |
| `retro` | mattpocock retro (user only) | |

Calls I made, for review:

- Debugging takes mattpocock's process: a red command first, then 3 to 5 ranked hypotheses. superpowers keeps the Iron Law and the red flags.
- sol-loop is seat B of `requesting-code-review`, not its own skill, so "sol loop" fires one skill.
- `improve-codebase-architecture` is no longer user-only, so the quarterly job starts it with the Skill tool.
- `dispatching-parallel-agents`, `using-git-worktrees`, `using-superpowers`, `triage`, `wizard`, and every mattpocock skill that is in progress are dropped.
