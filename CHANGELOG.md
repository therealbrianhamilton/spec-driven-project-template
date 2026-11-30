# Changelog

Newest first. Every change gets a dated entry: what changed and why. Changes that alter behavior
also change [SPEC.md](SPEC.md); docs-only changes and refactors are recorded only here.

## 2026-11-30 (verified-by check fix)

- **Fixed** the [docs test](tests/test_spec_docs.py)'s "Verified by:" check: it now needs
  the phrase at the start of a line in the requirement, not anywhere in its text. **Why:**
  `DOC-1`'s own wording quotes "Verified by:", so `DOC-1` would have passed with its real
  "Verified by:" line deleted. Found while bringing the same check over to agentic-sdlc. No
  requirement changed: this makes the test match what `DOC-1` already says.

## 2026-11-30 (handoff readiness)

- **Renamed** the project and repo to spec-driven-project-template. **Why:** the name says what
  it is when someone else picks it up.
- **Added** `EX-3` (a command-line entry point, [src/\_\_main\_\_.py](src/__main__.py)) and
  `DOC-1` to `DOC-3` in [SPEC.md](SPEC.md). **Why:** the spec's core flows described a command
  line that did not exist, and the docs checks had no requirements behind them.
- **Fixed** the [docs test](tests/test_spec_docs.py): mentions of repo docs and source files
  must now be links (only test modules were checked), links wrapped in code formatting are
  caught, and every requirement must have a "Verified by:" line. **Why:** it passed docs that
  broke the rules it claimed to check.
- **Added** [docs/GUIDE.md](docs/GUIDE.md), a [pre-commit hook](.githooks/pre-commit), a
  [pull request template](.github/pull_request_template.md) and an MIT [LICENSE](LICENSE), and
  moved the project-start interview, plan-mode, git and docs-linking rules into
  [CLAUDE.md](CLAUDE.md). **Why:** the method lived partly in one person's private Claude
  settings, so it would not reach anyone using the template.
- **Changed:** pinned ruff in [CI](.github/workflows/ci.yml), documented the gitleaks license
  needed by organization repos, and removed a stray reference to a "Product agent" from
  [DESIGN.md](DESIGN.md). **Why:** CI should only go red because of a code change.

## 2026-11-30

- **Added:** the project template: [SPEC.md](SPEC.md), [DESIGN.md](DESIGN.md),
  [CLAUDE.md](CLAUDE.md), [AGENTS.md](AGENTS.md), [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md),
  a worked example (`EX-1`, `EX-2`) with tests, a docs test, CI, and git and lint settings.
  **Why:** give new projects the same spec-driven starting point from day one, so the first
  commit already has a spec, a design file and a test that checks the docs.
