# Project name: working agreement

This file is read by Claude Code and any other AI agent working here. Follow it on every change.
[README.md](README.md) explains the project for people, and [docs/GUIDE.md](docs/GUIDE.md)
explains why it works this way; this file holds the rules.

## Non-negotiable: spec-driven development

[SPEC.md](SPEC.md) is the source of truth for what this project does and why, as numbered
requirements with the tests that verify each one. [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)
is how it is built. Read both before changing behavior.

- **A new project starts with an interview, not code.** If [SPEC.md](SPEC.md) still holds the
  template's example, interview the user first (users and goal, scope, security and privacy,
  data, look and feel, non-functional needs), then draft [SPEC.md](SPEC.md) version 0 and open
  it as its own pull request before writing any code.
- Every behavior change starts in [SPEC.md](SPEC.md): add or edit the requirement in the same
  change as its tests and code, and list the requirement IDs in the pull request.
- Propose the spec diff first, then the tests, then the code.
- An approved plan (including plan mode) is a draft spec change: its first step is editing
  [SPEC.md](SPEC.md), not keeping the plan file as the record.
- Edit requirements in place so the spec always describes the system as it is now. Never append
  "revisions".
- Decisions go in [SPEC.md](SPEC.md) (behavior), [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)
  (structure) or [DESIGN.md](DESIGN.md) (look), never only in chat or memory.
- If code and spec disagree, say which one is wrong and fix it explicitly. Never let them drift.
- A docs-only change or a refactor (behavior and requirements unchanged, existing tests pass
  unchanged) skips [SPEC.md](SPEC.md) but adds a [CHANGELOG.md](CHANGELOG.md) entry with the
  date, what changed and why.

## Non-negotiable: simple, secure, maintainable (SOLID, DRY, KISS)

- **KISS first.** Choose the simplest design that meets today's requirement. No speculative
  abstractions, config knobs or layers "for later". Standard library before a new dependency.
- **DRY.** One source of truth for each rule, constant and schema. Extract shared code on the
  second or third real repetition, not the first guess.
- **SOLID, applied pragmatically.** Small modules with one reason to change. Inject
  dependencies (clocks, clients, file paths, output streams) so code can be tested without
  mocking internals.
- **Secure by default.** Validate input at the boundaries, treat external input as untrusted,
  fail closed, and never log or print secrets.
- When principles conflict, resolve them in the order **secure, then simple, then maintainable**,
  and say so.

## Non-negotiable: tests

- Every requirement has a test, named in its "Verified by:" line. Name or comment tests with
  the requirement ID.
- **The code must satisfy the test, never the other way around.** A failing test is fixed in
  the code. Never edit, skip, loosen or delete a test to turn a failure into a pass. Adding
  tests is always fine.
- Changing an existing test needs a stated reason. List every changed test (file, what, why)
  in the pull request so a reviewer can check it. If a test looks wrong, report it with the
  evidence instead of changing it.
- Run the full suite and the linter before every commit, and gate the commit on them with `&&`,
  never `;` (`tests && lint && git commit`). Never commit a red build. The
  [pre-commit hook](.githooks/pre-commit) enforces this once it is turned on.

## Design system

[DESIGN.md](DESIGN.md) is the single source of visual design decisions. Read it before any
user-facing work, use only its values, and record every new decision there, with a Decision log
line, in the same change. `TBD` means undecided: ask, don't guess. Accessibility is WCAG 2.2
Level AA and is not optional; compute a color's contrast ratio before adopting it.

## Docs

- Update [README.md](README.md) and [CHANGELOG.md](CHANGELOG.md) with every change, not just at
  creation. The changelog entry has the date, what changed and why.
- Every reference to a file in this repo is a relative link, every time it appears. Section and
  requirement references link to the heading, as in [EX-1](SPEC.md#41-greeting).
- Never put a link inside code formatting (it renders as plain text); put the code inside the
  link instead, as in [`greeting.py`](src/greeting.py).
- Long docs open with a linked contents list and a "related docs" line. Headings are plain words.
- The [docs test](tests/test_spec_docs.py) checks links, mentions and requirement IDs.

## Secrets and personal data

- Runtime output and anything personal goes under `data/`, which [.gitignore](.gitignore) excludes.
- Never commit personal data (names, emails, phone numbers, addresses, pay figures), secrets,
  keys or tokens, including in tests, config files and commit messages. The CI secret scan is a
  backstop, not permission to be careless.
- Settings belong in one config file, not hardcoded in scripts.
- If personal data is found in git history, stop new commits from adding it and tell the user.
  Never rewrite history unless the user asks; [docs/GUIDE.md](docs/GUIDE.md) explains how.

## Working practices

- Edit files with the Edit tool, not inline scripts in shell heredocs; those fail silently on
  escape sequences.
- Check small facts (dates, names, versions) against a source before writing them; ask when
  unsure.

## Commands

- Lint: `python -m ruff check .`
- Tests: `python -m unittest discover -s tests -t .`
- One-time setup: `git config core.hooksPath .githooks`

## Git: humans merge

Create branches, commit and open pull requests without asking. Never merge a pull request,
force-push, or skip hooks, even when asked to "finish" one: a person reviews and merges. After
they merge, sync `main` and delete the stale local branch.
