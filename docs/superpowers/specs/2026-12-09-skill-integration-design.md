# The skills hand work to each other, and to impeccable

Date: 2026-12-09. Status: approved. The owner approved the UX parts (the prototype steps, the audit before review, the quarterly audit). Claude approved the technical design (absentee rules).

## Intent

The owner asked on 2026-12-08 for impeccable's shape step in the skill `prototype`. The first change (`9ce6396`) added the step and nothing else. The owner then asked:

> I want you to review all of my skills to make sure they're well integrated with each other and see if any of impeccable skills need to be better incorporated it any of them.

Why: each skill came from one of three upstream sets, and impeccable is a fourth. Each one reads well alone. The faults are at the hand-offs, where one skill's output is the next skill's input.

## What the review found

- No skill named impeccable. 29 design specs written since 2026-11-21 name neither impeccable nor a surface brief, and several describe screens. No app holds an impeccable critique record.
- Nothing in `prototype` made the confirmed brief steer the variants: control runs built two versions in 3 of 5 runs, and a switcher bar in 2 of 5. The review expected `prototype` to repeat `brainstorming`'s questions; no control run did.
- Implementer subagents got a brief with no name of our test skills.
- Seat B's brief told Sol to flag low-value tests, and our rule gives each fix one test.
- Four repos keep their glossary in `CONTEXT.md`, and only `domain-modeling` knew.
- Two upstream lines pointed nowhere: the tracker doc of `wayfinder` and the "model blurb" of sol-loop. One conflicted with our setup: `retro` reports a repo with no pre-commit hook and no CI job.

The review also named ten more faults at the hand-offs. Their control runs showed none of them (see "Process branch"), so they got no rule.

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
8. **The gates table of the absentee `AGENTS.md`.** impeccable's questions come in a plain reply and skip what the thread, the spec, or the surface brief answers. `live`, `generate`, and the decision page (`serve-question`) need a browser page on devbox that the owner cannot open, so no agent starts them: the cards go through `html_preview` and `html_render`. Control: 1 of 3 runs on the old row served the decision page and gave the owner its devbox address. New row: 0 of 7. Only `audit`, the detector, and `doctor` run with no owner. The first draft also banned a comp-led build; the Opus review showed that its reason was wrong (it needs image generation, not a served page), so the ban went.

Measured on 2026-12-09, plugin 4.13.1, not signed in: the dealer makes one call to `impeccable.style` and sends 570 bytes, the TLS handshake included, so no project file fits in it. The report save of `audit`, the detector, and the context load make no call.

### Process branch: hand-offs between the skills

Each planned rule first got a control: 2 runs of its situation on the old text. A rule stayed only when the control showed its fault.

9. **Implementer briefs** name `test-driven-development`, `verification-before-completion`, and the proof command. Control: 0 of 2 briefs named a skill. New text: 5 of 5.
10. **Seat B's brief** states our test rule: "In this repo, each fix to code gets one test that fails without it, and a fix to prose gets none. Do not flag such a test as low-value, and ask for no test of prose." Control: 0 of 2. New text: 5 of 5, on the first wording ("Each fix in this repo ..."), which the Opus review narrowed. Sol's review then added the exception for prose, because `test-driven-development` writes no test for prose.
11. **Glossary.** One rule in `~/.codex/AGENTS.md`, which every agent loads in every repo: a repo with `CONTEXT.md` and no `GLOSSARY.md` uses `CONTEXT.md`. The bullet left `domain-modeling`. Control: 1 of 2 runs of `test-driven-development` skipped `CONTEXT.md`. With the rule: 5 of 5 read it. `NAMES.md` maps skill names, and no agent opens it for a file name.
12. **Pointers**, which need no micro-test: `wayfinder` names upstream's GitHub tracker doc; `finishing-a-development-branch` names `pr`; `pr` puts Sol's line above the attribution lines, only after an approval; `retro` does not report a missing pre-commit hook or CI job, and still reports a check that the proof command leaves out.

Cut, because 2 of 2 control runs already did the right thing with the old text:

| Planned rule | What the old text already did |
| --- | --- |
| The task review has one seat | One task reviewer on `sonnet`; both seats only at the final review. |
| `requesting-code-review` owns the fix rounds of the final review | A fix, then Sol round 2, up to the budget. No run stopped at upstream's one fix wave. |
| A rule for a review with no Sol route | No merge; a `PLANNED.md` item for seat B after the limit ends; one line to the owner. |
| A rule for a dispute at the end of the budget | A recorded ruling, a report that says "not approved", then the merge. |
| A fix that changes the approved UX goes to the owner | Both runs kept the approved page and named the owner for a change. |
| Grilling only, with no design doc | A resolution comment and an ADR offer; no design doc, no plan. |
| Research subagents share one worktree | Each brief made its own worktree for the `research/<name>` branch, as upstream says. |
| A prototype ticket's verdict in the resolution comment | The surface brief, the commit message, and a comment that points to them. |
| Seams from the design doc | Both runs took the seams from the spec. |
| One proof-command run for one commit | No run repeated the command. |

Also cut, with no test: the skips of the browser-tab offer and of the plan link (`brainstorming` already skips the section, and the global rules cover a link to a devbox file), and the links from `systematic-debugging` to other skills.

## Testing decisions

- `bin/test` proves every path, heading, and name row, and the wrapper.
- New wording that shapes behavior gets a micro-test, as `writing-for-agents` says: a control with the old text (2 or 3 runs), then 5 runs of the new text when the control shows the fault. A scenario gives a subagent the skill text and a situation, and asks for its next actions. The rule passes when the new text changes the actions and the control shows the fault.
- A skip of an upstream section and a pointer need only `bin/test`.

## Out of scope

- The quarterly audit of each app is not in this repo: it is a step of `/home/myasonik/Workspace/absentee/maintenance/quarterly.md`.
- Edits to the Product repo and the high-touch repos.
