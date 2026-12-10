# skills

The skill set of Claude Code and Codex on devbox. It merges the best of `obra/superpowers`, `mattpocock/skills`, and the `sol-loop` skill of `t3dotgg/tstack`. The skills `prototype` and `brainstorming` also read the shape step of `pbakaus/impeccable`, and five skills hand screen work to the impeccable plugin of Claude Code. It replaced the superpowers and mattpocock-skills plugins on 2026-11-21. Designs: `docs/superpowers/specs/2026-11-21-merged-skills-design.md`, and `docs/superpowers/specs/2026-12-09-skill-integration-design.md` for the hand-offs between the skills.

## How an agent gets a skill

1. `bin/install` links each folder in `skills/` into `~/.claude/skills/` and `~/.codex/skills/`.
2. Each agent lists the skill by its description and starts it when a task matches. That is the harness's own behavior; no rule or hook pushes it.
3. The skill names upstream files under `vendor/` by absolute path and exact heading. The agent reads them, then applies the skill's own changes, which win.

## Files in this folder

| Path | What it holds |
| --- | --- |
| `skills/<name>/SKILL.md` | Our skills. Each one is an overlay on upstream text. |
| `vendor/<source>/` | A copy of upstream. `bin/update-vendor` writes it; never edit it by hand. |
| `vendor/sources.json` | Each source: its repo, what it tracks, the copied commit, and the copied paths. |
| `NAMES.md` | Every upstream skill name, and our skill that covers it, or "dropped" with a reason. |
| `bin/update-vendor` | Fetches the newest release tag (or branch head) of each source into `vendor/`. `--check` only prints. |
| `bin/install` | Makes the skill links. Removes a link into this repo whose skill is gone. |
| `bin/test` | The proof command. `bin/test --refs` prints which of our skills read each upstream file. |
| `bin/impeccable` | Runs the CLI of the impeccable plugin that Claude Code uses on this machine. The skills name this path. |
| `tests/` | The checks that `bin/test` runs. |

## Skill format

```
---
name: <folder name>
description: Use when <triggers only>.
---

# <Title>

## Read and follow

1. `/home/myasonik/Workspace/absentee/skills/vendor/<source>/<path>`, sections "<exact heading>" and "<exact heading>".

## Our changes

- <which source wins on a conflict, and our additions>

Where an upstream file names another skill, use `/home/myasonik/Workspace/absentee/skills/NAMES.md`.
```

- Every double-quoted text on a line with one vendor path is a heading of that file. A name that ends with `...` matches a heading that starts with the rest.
- A skill keeps the upstream name of its base skill, so old references keep working.
- `bin/test` fails when a path or a heading is missing, when an upstream skill has no row in `NAMES.md`, when a name collides with a built-in skill, or when the last line is missing.

## Parts outside this folder

- The links in `~/.claude/skills/` and `~/.codex/skills/`.
- The section "Skills" in `~/.codex/AGENTS.md`: where the set lives, and the rule for a repo whose glossary is `CONTEXT.md`. No repo outside `vendor/` uses an old skill name; `absentee/check` reports one in an absentee repo.
- The monthly maintenance step in `/home/myasonik/Workspace/absentee/maintenance/monthly.md`.
- The skill paths in `/home/myasonik/Workspace/absentee/bin/maintenance` (Codex fix threads).

## Design decisions

- Public since 2026-12-08, so that the owner can show the skill set. It is for reading, not for installing: the skills name files by absolute paths on devbox, and they stay that way (the owner's choice).
- A committed copy, not links to GitHub: the agents read it with no network, Codex's sandbox can read it, and each update is a reviewable diff.
- Release tags, not `main`, for superpowers and mattpocock-skills. tstack has no tags, so it follows `main`.
- impeccable tags its skill releases `skill-vX.Y.Z`, so its source sets `"tag_prefix": "skill-"`. The vendor copy holds only `skill/reference/shape.md`, with `LICENSE` and `NOTICE.md`. Claude Code has the whole impeccable plugin, but Codex has none, so both agents read shape from this copy (2026-12-08). The copy and the plugin update apart, so their versions can differ.
- impeccable has no overlay skill here. The plugin's own skill starts by itself, and a skill of ours with that name hides it or loses to it. Our skills name it at each stage of screen work instead: the questions (`brainstorming`), the layouts (`prototype`), the build (`executing-plans`), the detector (`verification-before-completion`), and the audit (`requesting-code-review`). The plugin's folder name holds its version, so the skills call its CLI through `bin/impeccable` (2026-12-09).
- No SessionStart hook and no "always check the skills" rule. Both harnesses list each skill's description and start a matching skill by themselves. The superpowers hook added a forceful reminder; the owner judged it an anti-pattern on 2026-11-21. If skill use drops, look at the descriptions first.

## Common commands

| Command | What it does |
| --- | --- |
| `bin/test` | Runs every check. |
| `bin/update-vendor --check` | Prints which sources have a newer release. |
| `bin/update-vendor` | Copies the newer releases into `vendor/`. |
| `git diff -- vendor/` | Shows what upstream changed. |
| `bin/install` | Links the skills for both agents. |
| `bin/impeccable detect --json <files>` | Runs impeccable's design detector on UI files, from an app's root. `[]` means clean. |

## Set up from scratch

1. `git clone git@github.com:myasonik/skills.git /home/myasonik/Workspace/absentee/skills`
2. `bin/test`
3. `bin/install`
