# Working spec-first with Claude Code

Why this template is shaped the way it is, and how to work in it day to day. Read this once
before your first project; [CLAUDE.md](../CLAUDE.md) holds the rules Claude follows.

**Related docs:** [README.md](../README.md) · [SPEC.md](../SPEC.md) · [CLAUDE.md](../CLAUDE.md) · [ARCHITECTURE.md](ARCHITECTURE.md) · [DESIGN.md](../DESIGN.md) · [CHANGELOG.md](../CHANGELOG.md)

**Contents**

1. [The core idea](#the-core-idea)
2. [Day zero: before the first line of code](#day-zero-before-the-first-line-of-code)
3. [Every change after that](#every-change-after-that)
4. [Writing good requirements](#writing-good-requirements)
5. [Prompts that work](#prompts-that-work)
6. [Guardrails and why they exist](#guardrails-and-why-they-exist)
7. [Your own global CLAUDE.md](#your-own-global-claudemd)
8. [Anti-patterns to avoid](#anti-patterns-to-avoid)

## The core idea

**The spec is the source of truth for what the system does and why. Code is how. Every change
starts by changing the spec.**

Without a spec in the repo, a project drifts in predictable ways: the plan lives in a chat or a
plan file nobody versions, decisions get appended as "revisions" or exist only in memory, the
README quietly becomes the spec, and tests exist without anything saying which promise each one
keeps. Writing a spec afterwards costs more than writing it first, and it usually turns up a
claim the code doesn't actually keep.

Five rules prevent that:

1. **The spec lives in the repo** ([SPEC.md](../SPEC.md)) and changes in pull requests like code.
2. **It's a living spec, not a frozen plan.** After a merge it describes the system as it now
   is. Edit requirements in place; never append "revisions".
3. **Requirements are numbered** (`AUTH-3`, `SEC-1`) so pull requests, tests and conversations
   can cite them.
4. **Every requirement names the tests that verify it.** A requirement with no test is a wish.
   The [docs test](../tests/test_spec_docs.py) fails if one is missing.
5. **Spec, tests and code change in the same pull request**, spec first. The pull request lists
   the IDs it touched.

## Day zero: before the first line of code

Plan on an hour or two. It's the cheapest hour of the project.

1. **Get interviewed.** Ask Claude to interview you before planning anything: users and goal,
   scope, security and privacy, data, look and feel, and non-functional needs (cost,
   platforms, accessibility). Answer, then have it draft the spec from your answers.
2. **Rewrite [SPEC.md](../SPEC.md) as version 0**: purpose, goals and **non-goals**, actors,
   core flows, numbered "must" requirements, security and privacy, non-functional needs, and
   known gaps. It's fine to ship v0 with open questions, as long as they're written down.
3. **Fill in the companions**, short at first: [ARCHITECTURE.md](ARCHITECTURE.md) (modules,
   data, flow; five bullets beat none) and [DESIGN.md](../DESIGN.md) once there's a screen.
4. **Review the spec as its own first pull request**, before any code. Reading it slowly now is
   where you catch missing failure behavior, limits, and who is allowed to do what.

## Every change after that

1. **Spec first.** Write or edit the requirement (or ask Claude to propose it) and read that
   diff before anything else. If you can't write the requirement, you don't understand the
   change yet.
2. **Tests next**, one per acceptance criterion, named or commented with the requirement ID.
3. **Then code**, until the tests pass.
4. **The pull request lists the requirement IDs** it adds, changes or removes, and every
   existing test it changed. The [pull request template](../.github/pull_request_template.md)
   asks for both.
5. **After the merge, the spec is true.** If code and spec later disagree, decide which is wrong
   and fix that one on purpose.

**No behavior change, no spec change.** Docs-only changes and refactors (behavior unchanged,
existing tests passing unchanged) skip [SPEC.md](../SPEC.md) but add a dated
[CHANGELOG.md](../CHANGELOG.md) entry saying what changed and why.

**Plan mode:** treat Claude's plan as a *draft spec change*. Once you approve it, the first step
is editing [SPEC.md](../SPEC.md), not keeping the plan file as the record.

## Writing good requirements

- **Testable and observable.** "A blank name is refused with an error" is good. "Input handling
  works well" is not.
- **One behavior each.** Split anything with "and also".
- **Include failure and edge behavior**: limits, invalid input, what happens on a crash or
  timeout.
- **Say what and why, not how.** Modules and libraries belong in
  [ARCHITECTURE.md](ARCHITECTURE.md); colors and fonts belong in [DESIGN.md](../DESIGN.md).
- **Keep it short.** The spec should be readable in one sitting.

## Prompts that work

- "Interview me about this project before you plan anything."
- "Propose the spec change for this, then stop." Read it, then: "Now the tests, then the code."
- "Before you start, tell me if the code and the spec disagree anywhere you'll touch."
- "Open a pull request when the tests pass." (Claude opens it; you review and merge.)
- After a merge: "I merged it. Sync main and clean up the branch."

Keep decisions **in the spec, not in chat or memory.** Claude's memory is for how you like to
work; the spec is for what the system does. A decision that only exists in a conversation will
be lost.

## Guardrails and why they exist

Each rule in [CLAUDE.md](../CLAUDE.md) came from something that went wrong.

| Guardrail | What it prevents |
|---|---|
| Tests and lint pass before every commit, gated with `&&` | A broken test file once got committed and opened as a pull request because the test run and the commit were separated by `;`. The [pre-commit hook](../.githooks/pre-commit) now enforces it locally. |
| Never edit a test to make it pass | An agent "fixing" a failure by loosening the check that caught it. |
| Humans merge | A pull request merged before the last pushed commit reached it, so fixes went missing from `main`. Check the pull request's latest commit matches your last push before merging. |
| Use the Edit tool, not inline scripts, to change files | Scripted edits through shell heredocs have failed silently on escape sequences and left duplicate code the tests didn't catch. |
| Personal data and runtime output live in `data/` | Real names, emails and figures ending up in git history, where removing them means rewriting history. |
| Every file mention is a link, checked by a test | Docs that rot quietly as files move. |

**If personal data ever lands in git history,** stop new commits from including it first. Then
treat the cleanup as its own planned change: `git filter-repo` must cover three places, not
one: file contents, commit messages, and the author and committer email on every commit
(`git log --pretty="%an %ae"` shows it). Verify on a fresh clone of the pushed repo, and check
config files as carefully as the obviously personal ones.

## Your own global CLAUDE.md

[CLAUDE.md](../CLAUDE.md) in this repo travels with the project. Rules about *you* belong in
your personal file at `~/.claude/CLAUDE.md`, which Claude reads in every project. Good things
to put there:

- "Every new project starts from spec-driven-project-template, spec first."
- Your git workflow: Claude may branch, commit and open pull requests; you merge.
- How you want explanations (for example, "explain the Python behind each change").
- Any hard limits (for example, "never send email for me; show me a suggested draft").

Keep project rules out of it, so the repo stays the single source for anyone else who works
on the project.

## Anti-patterns to avoid

| Anti-pattern | Instead |
|---|---|
| Spec in a plan file, a chat, or a doc outside the repo | [SPEC.md](../SPEC.md) in the repo, changed by pull request |
| "Revisions" appended to an old plan | Edit the requirement so the spec reads as current truth |
| Spec updated after the code | Spec diff first, in the same pull request |
| Requirements without tests | Every requirement has a "Verified by:" line |
| A spec that mirrors the code line by line | What and why in the spec, how in [ARCHITECTURE.md](ARCHITECTURE.md) |
| The README as the de facto spec | README is how to use it; the spec is what it must do |
