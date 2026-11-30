# Project name: working agreement

This file is read by Claude Code and any other AI agent working here. Follow it on every change.
[README.md](README.md) explains the project for people; this file holds the rules.

## Non-negotiable: spec-driven development

[SPEC.md](SPEC.md) is the source of truth for what this project does and why, as numbered
requirements with the tests that verify each one. [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)
is how it is built.

- Every behavior change starts in [SPEC.md](SPEC.md): add or edit the requirement in the same
  change as its tests and code, and list the requirement IDs in the pull request.
- Propose the spec diff first, then the tests, then the code.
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
  dependencies (clocks, clients, file paths) so code can be tested without mocking internals.
- **Secure by default.** Validate input at the boundaries, treat external input as untrusted,
  fail closed, and never log or print secrets.
- When principles conflict, resolve them in the order **secure, then simple, then maintainable**.

## Non-negotiable: tests

- Every requirement has a test. Name tests after the requirement ID where it helps.
- **The code must satisfy the test, never the other way around.** A failing test is fixed in
  the code. Never edit, skip, loosen or delete a test to turn a failure into a pass. Adding
  tests is always fine.
- Changing an existing test needs a stated reason. List every changed test (file, what, why)
  in the pull request so a reviewer can check it.
- Run the full suite and the linter before every commit, and gate the commit on them
  (`tests && lint && git commit`). Never commit a red build.

## Design system

[DESIGN.md](DESIGN.md) is the single source of visual design decisions. Read it before any
user-facing work, use only its values, and record every new decision there in the same change.
`TBD` means undecided: ask, don't guess. Accessibility is WCAG 2.2 Level AA and is not optional.

## Docs

- Update [README.md](README.md) and [CHANGELOG.md](CHANGELOG.md) with every change, not just at
  creation. The changelog entry has the date, what changed and why.
- Every reference to a file in this repo is a relative link, every time it appears. The
  [docs test](tests/test_spec_docs.py) checks the links and the requirement IDs.

## Secrets and personal data

- Runtime output and anything personal goes under `data/`, which [.gitignore](.gitignore) excludes.
- Never commit personal data, secrets, keys or tokens. The CI secret scan is a backstop, not
  permission to be careless.
- Settings belong in one config file, not hardcoded in scripts.

## Commands

- Lint: `python -m ruff check .`
- Tests: `python -m unittest discover -s tests -t .`

## Humans merge

Open pull requests, but never merge them, force-push, or skip hooks. A person reviews and merges.
