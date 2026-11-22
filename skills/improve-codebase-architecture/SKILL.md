---
name: improve-codebase-architecture
description: Use when someone asks for an architecture review of a codebase or for deepening opportunities, including the quarterly maintenance review.
---

# Improve codebase architecture

## Read and follow

1. `/home/myasonik/Workspace/absentee/skills/vendor/mattpocock-skills/skills/engineering/improve-codebase-architecture/SKILL.md`, the whole file.
2. `/home/myasonik/Workspace/absentee/skills/vendor/mattpocock-skills/skills/engineering/improve-codebase-architecture/HTML-REPORT.md`, for the report.

## Our changes

- Do not run `xdg-open`. In a T3 thread, show the report with `html_preview` and `html_render`. In a run with no T3 tools, write the candidates into the log instead.
- The report uses a dark theme only, and an exact Mermaid version from cdnjs or jsdelivr, never a bare major version.
- With no Agent tool (for example in `claude -p`), explore and design twice inline.
- The work mode decides who picks a candidate and who answers the grilling. An absentee project and the maintenance jobs decide alone and record each answer.

Where an upstream file names another skill, use `/home/myasonik/Workspace/absentee/skills/NAMES.md`.
