# Project name

One sentence: what this project is and who it is for.

**Status:** template. Replace this section when the project has a real purpose.

**Contents**

- [Quick start](#quick-start)
- [What is in this template](#what-is-in-this-template)
- [Starting a new project from it](#starting-a-new-project-from-it)
- [How the pieces fit together](#how-the-pieces-fit-together)

## Quick start

Requires Python 3.13 or newer.

```powershell
python -m unittest discover -s tests -t .
python -m ruff check .
```

Run the example:

```powershell
python -c "from src.greeting import greet; print(greet('Ada'))"
```

Install the linter once (it is a dev tool, not a runtime dependency):

```powershell
python -m pip install ruff
```

## What is in this template

| File | Purpose |
|---|---|
| [SPEC.md](SPEC.md) | What the project does and why: numbered requirements, each linked to its tests. |
| [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) | How it is built: modules, data and flow. |
| [DESIGN.md](DESIGN.md) | Visual design decisions (fonts, colors, components) and the accessibility baseline. |
| [CLAUDE.md](CLAUDE.md) | Working rules for Claude Code and other AI agents. |
| [AGENTS.md](AGENTS.md) | Pointer for non-Claude agents to read [CLAUDE.md](CLAUDE.md). |
| [CHANGELOG.md](CHANGELOG.md) | Dated record of every change and why it was made. |
| [src/greeting.py](src/greeting.py) | A tiny worked example of a requirement, its code and its tests. |
| [tests/test_greeting.py](tests/test_greeting.py) | Tests for the example. |
| [tests/test_spec_docs.py](tests/test_spec_docs.py) | Checks that the docs link correctly and that requirement IDs are consistent. |
| [ruff.toml](ruff.toml) | Linter settings. |
| [.github/workflows/ci.yml](.github/workflows/ci.yml) | CI: lint, tests and a secret scan on every pull request. |
| [.gitignore](.gitignore), [.gitattributes](.gitattributes), [.editorconfig](.editorconfig) | Keep git clean on Windows and macOS. |

## Starting a new project from it

1. **Copy the folder** (or use it as a GitHub template) and rename the project everywhere
   you see "Project name".
2. **Interview yourself or an AI assistant first.** Cover users and goal, scope, security and
   privacy, data, look and feel, and non-functional needs. Write the answers down.
3. **Write `SPEC.md` version 0** from those answers: purpose, goals, non-goals, actors, flows,
   numbered requirements, and known gaps. Keep it readable in one sitting.
4. **Fill in [DESIGN.md](DESIGN.md)** when the project has a screen. Until then, leave it as
   is; it still serves as the place to record decisions.
5. **Delete the example.** Remove `src/greeting.py`, its test, and the EX-1 and EX-2 entries,
   then write your own first requirement and its test.
6. **Open the spec as its own pull request** and review it before any code.

## How the pieces fit together

- **Spec first.** [SPEC.md](SPEC.md) states what must be true. Every requirement names the tests
  that check it, so an untested requirement is visible.
- **Docs stay honest.** [tests/test_spec_docs.py](tests/test_spec_docs.py) fails when a
  requirement ID is duplicated, a cited test file is missing, a link is broken, or a file is
  mentioned without a link. Run it with the other tests.
- **Changes are recorded.** [CHANGELOG.md](CHANGELOG.md) gets an entry for every change,
  including docs-only changes and refactors that skip the spec.
- **Automation backs up discipline.** CI runs lint, tests and a secret scan on every pull request.
  Only a person merges.
- **Personal and runtime data stay out of git.** They go in `data/`, which is ignored.

### Language note

The template assumes Python with the standard-library `unittest` and the `ruff` linter, so it
needs no third-party test framework. For another language, keep the same structure and change
the commands in [CLAUDE.md](CLAUDE.md), [AGENTS.md](AGENTS.md) and the CI workflow.
