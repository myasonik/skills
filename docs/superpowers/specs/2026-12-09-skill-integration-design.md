# The skills hand work to each other, and to impeccable

Date: 2026-12-09. Status: approved. The owner approved the UX parts (the prototype steps, the audit before review, the quarterly audit). Claude approved the technical design (absentee rules).

## Intent

The owner asked on 2026-12-08 for impeccable's shape step in the skill `prototype`. The first change (`9ce6396`) added the step and nothing else. The owner then asked:

> I want you to review all of my skills to make sure they're well integrated with each other and see if any of impeccable skills need to be better incorporated it any of them.

Why: each skill came from one of three upstream sets, and impeccable is a fourth. Each one reads well alone. The faults are at the hand-offs, where one skill's output is the next skill's input.

## What the review found

- No skill named impeccable. 29 design specs written since 2026-11-21 name neither impeccable nor a surface brief, and several describe screens. No app holds an impeccable critique record.
- `prototype` asked its questions again after `brainstorming` asked them, and nothing made the confirmed brief steer the variants.
- Upstream's subagent method allows one fix round after the final review. Our review skills run several. Upstream also deletes the review ledger before `finishing-a-development-branch` needs proof of the approval.
- Upstream orders a review after each task, and our rule gave every review both seats.
- `NAMES.md` sent "grilling" to all of `brainstorming`, so a grilling ticket of `wayfinder` ended in a spec and a plan.
- `wayfinder` research subagents each check out a branch, but a T3 thread has one worktree.
- `prototype` moved the worktree to its throwaway branch, so the verdict could land there.
- Implementer subagents never heard of our test rules.
- Four repos keep their glossary in `CONTEXT.md`, and only `domain-modeling` knew.

## Goals

- A screen passes through impeccable at every stage: interview, prototype, build, check, review.
- Each hand-off between two skills has one owner and one rule.
- A rule that a tool can run is a command, not prose: the detector is one.

## Non-goals

- No overlay skill for impeccable. The plugin's own skill starts by itself, and an overlay with the same name hides it or loses to it.
- No copy of more impeccable files into `vendor/`. Only `shape.md` holds text that both agents read.
- No fixed place for impeccable's `critique`, `polish`, and refine commands. They hold UX judgment, so the owner calls them.

## Decisions

### Design branch: impeccable joins

1. **`bin/impeccable`.** The plugin's folder name holds its version, so no fixed path to its CLI lasts. The script runs the newest launcher that Claude Code did not mark as orphaned. Skills, Codex, and `claude -p` jobs call it. `tests/test_impeccable_wrapper.py` proves it with a fake launcher. Each command runs from the repo's root, where `PRODUCT.md` is: from `app/`, impeccable finds no product file and no surface brief.
2. **`prototype`, UI steps.** Read first; ask only open topics; the brief lists what every layout keeps and what the layouts test; layout A is the familiar standard, and impeccable's dealer picks B and C from a list of five to seven; screenshots only, with no switcher bar (the owner, 2026-12-09: "screenshots only"); the verdict goes into the route's surface brief in the owner's words, so the build treats the layout as pinned. impeccable's flow records a pinned direction as `seed: none (pinned)` and skips its own round: with the verdict in the brief, 3 of 3 test runs skipped the dealer, and without it, 2 of 2 ran the dealer. The write replaces the whole brief, so the step starts from the old body.
3. **`prototype`, branch.** Screenshots stay outside the repo while `prototype/<name>` is checked out. After the verdict: commit the code there, check out the thread's branch, then write the record. No prototype code goes to the thread's branch.
4. **`brainstorming`.** A change with a screen also asks shape's topics. A new app runs impeccable's `init` and direction round from the approved design doc. A rule that sends competing layouts to `prototype` was cut: in its micro-test, the old text already did that in 3 of 3 runs.
5. **`executing-plans`.** The brief of a screen task names the skill `impeccable`, the route, and the design doc.
6. **`verification-before-completion`.** A UI change needs a clean detector run.
7. **`requesting-code-review`.** A branch that adds or reshapes a screen gets impeccable's `audit` before seat A.
8. **The gates table of the absentee `AGENTS.md`.** impeccable's questions come in a plain reply and skip what the thread, the spec, or the surface brief answers. `live`, `generate`, a comp-led build, and the decision page need a browser page on devbox that the owner cannot open, so no agent starts them.

Measured on 2026-12-09, plugin 4.13.1, not signed in: the dealer makes one call to `impeccable.style` and sends 570 bytes, the TLS handshake included, so no project file fits in it. The report save of `audit`, the detector, and the context load make no call.

### Process branch: hand-offs between the skills

9. **Final review.** `requesting-code-review` owns the fix rounds; the one-round limit of upstream's `final-review.md` does not apply. The task review is `executing-plans`' own reviewer, with one seat. The final reply names each seat's model, effort, verdict, and commit, and `finishing-a-development-branch` reads the approval there. A review that ends with no approval has one rule for each work mode.
10. **Implementer briefs** name `test-driven-development` and `verification-before-completion`.
11. **Grilling only.** When another skill calls for grilling, `brainstorming` runs its questions and returns the decisions, with no design doc and no plan.
12. **`wayfinder`.** A research subagent writes a file in `docs/research/` and never checks out a branch. A prototype ticket's verdict goes in its resolution comment. The tracker doc is upstream's GitHub file.
13. **Tests.** `test-driven-development` takes the seams from the design doc when it names them. A proof-command run counts for its commit, so one commit gets one run. Seat B's brief states our test rule, so Sol does not flag the test that each fix needs.
14. **Glossary.** One rule in `~/.codex/AGENTS.md`, which every agent loads in every repo: a repo with `CONTEXT.md` and no `GLOSSARY.md` uses `CONTEXT.md`. `NAMES.md` maps skill names, and no agent opens it for a file name.
15. **Stale upstream text.** Four lines get a skip: the browser-tab offer, the plan link, the pre-commit finding, and the tracker setup.
16. **Links.** `finishing-a-development-branch` names `pr`. Sol's line in a pull request goes above the attribution lines.

## Testing decisions

- `bin/test` proves every path, heading, and name row, and the wrapper.
- New wording that shapes behavior gets a micro-test, as `writing-for-agents` says: a control with the old text, and 5 runs for each arm. A scenario gives a subagent the skill text and a situation, and asks for its next actions. The rule passes when the new text changes the actions and the control shows the fault.
- A skip of an upstream section and a pointer need only `bin/test`.

## Out of scope

- The quarterly audit of each app. It is an item in the absentee `PLANNED.md`, because the quarterly prompt lives in that repo.
- Edits to the Product repo and the high-touch repos.
