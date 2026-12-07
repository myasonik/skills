# Upstream skill names

An upstream file, a spec, or a plan can name a skill of superpowers, mattpocock-skills, or tstack. Use the skill in the second column. Skill names with a `superpowers:` or `mattpocock-skills:` prefix mean the same row. "dropped" means that no skill of ours covers it; follow the reason.

`bin/test` fails when an upstream skill has no row here.

| Upstream | Ours |
| --- | --- |
| superpowers:brainstorming | brainstorming |
| superpowers:diagnosing-superpowers | dropped: it files bug reports for the superpowers maintainers; use `retro` for a session review |
| superpowers:dispatching-parallel-agents | executing-plans |
| superpowers:executing-plans | executing-plans |
| superpowers:finishing-a-development-branch | finishing-a-development-branch |
| superpowers:receiving-code-review | receiving-code-review |
| superpowers:requesting-code-review | requesting-code-review |
| superpowers:subagent-driven-development | executing-plans |
| superpowers:systematic-debugging | systematic-debugging |
| superpowers:test-driven-development | test-driven-development |
| superpowers:using-git-worktrees | dropped: T3 makes the worktree of each thread; use that worktree |
| superpowers:using-superpowers | dropped: the section "Skills" of `~/.codex/AGENTS.md` holds the rule for both agents |
| superpowers:verification-before-completion | verification-before-completion |
| superpowers:writing-plans | writing-plans |
| superpowers:writing-skills | writing-for-agents |
| mattpocock-skills:ask-matt | dropped: a router for the mattpocock set; the skill list replaces it |
| mattpocock-skills:code-review | requesting-code-review |
| mattpocock-skills:codebase-design | codebase-design |
| mattpocock-skills:diagnosing-bugs | systematic-debugging |
| mattpocock-skills:domain-modeling | domain-modeling |
| mattpocock-skills:grill-with-docs | brainstorming |
| mattpocock-skills:implement | executing-plans |
| mattpocock-skills:implement-spec | executing-plans |
| mattpocock-skills:improve-codebase-architecture | improve-codebase-architecture |
| mattpocock-skills:pr | pr |
| mattpocock-skills:prototype | prototype |
| mattpocock-skills:research | research |
| mattpocock-skills:retro | retro |
| mattpocock-skills:setup-matt-pocock-skills | dropped: each of our skills names the layout and the tracker |
| mattpocock-skills:tdd | test-driven-development |
| mattpocock-skills:to-spec | brainstorming |
| mattpocock-skills:to-tickets | writing-plans |
| mattpocock-skills:triage | dropped: built for outside reporters; the owner is the only user |
| mattpocock-skills:wayfinder | wayfinder |
| mattpocock-skills:wizard | dropped: secrets come through `request_secret` or `agent-access`, and the owner works from a phone |
| mattpocock-skills:chief-of-staff | dropped: in progress upstream |
| mattpocock-skills:claude-handoff | dropped: in progress upstream; T3 threads cover it |
| mattpocock-skills:loop-me | dropped: in progress upstream |
| mattpocock-skills:setup-ts-deep-modules | dropped: in progress upstream; look again when it is released |
| mattpocock-skills:writing-beats | dropped: article writing |
| mattpocock-skills:writing-fragments | dropped: article writing |
| mattpocock-skills:writing-shape | dropped: article writing |
| mattpocock-skills:git-guardrails-claude-code | dropped: the auto-mode rules guard git |
| mattpocock-skills:migrate-to-shoehorn | dropped: a one-time TypeScript migration |
| mattpocock-skills:scaffold-exercises | dropped: course tooling |
| mattpocock-skills:setup-pre-commit | dropped: `check` and each proof command are the gate |
| mattpocock-skills:grill-me | brainstorming |
| mattpocock-skills:grilling | brainstorming |
| mattpocock-skills:handoff | dropped: T3 threads and worktree handoff cover it |
| mattpocock-skills:teach | dropped: no use; add it back if the owner asks |
| mattpocock-skills:to-questionnaire | dropped: no outside recipient |
| mattpocock-skills:wait-what | wait-what |
| mattpocock-skills:writing-for-agents | writing-for-agents |
| tstack:babysit-pr | dropped: only camellia merges through pull requests, and its AGENTS.md holds that loop |
| tstack:catch-up | dropped: it closes a thread's pull requests and posts handoff comments to teammates; no repo here has teammates, and a public post needs the owner's yes to its text |
| tstack:council | dropped: a review by three providers that the user starts by name; the owner asked only for sol-loop, and `requesting-code-review` holds the review seats |
| tstack:file-pr | pr |
| tstack:full-send | dropped: assumes a GitHub merge gate that only camellia uses |
| tstack:full-stop | dropped: belongs to full-send |
| tstack:leaving-pr-comments | dropped: no pull request reviews for other people |
| tstack:modernize | dropped: it brings old pull requests up to date; no repo here keeps old pull requests open |
| tstack:sol-loop | requesting-code-review |
| tstack:takeover | dropped: assumes a GitHub merge gate that only camellia uses |
