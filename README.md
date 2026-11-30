# spec-driven-project-template

A starting point for projects built spec-first with Claude Code: a living spec with numbered,
tested requirements, rules Claude follows on every change, a design system file, a docs test,
CI with a secret scan, and a tiny worked example. New to this way of working? Read
[docs/GUIDE.md](docs/GUIDE.md) first.

**Status:** template. When you start a project from it, replace this section with one sentence
on what your project is and who it is for.

**Contents**

- [Quick start](#quick-start)
- [What is in this template](#what-is-in-this-template)
- [Starting a new project from it](#starting-a-new-project-from-it)
- [How the pieces fit together](#how-the-pieces-fit-together)
- [License](#license)

## Quick start

Requires Python 3.13 or newer and git.

Install the linter once (it is a dev tool, not a runtime dependency) and turn on the
pre-commit hook, which blocks a commit unless the tests and the linter pass:

```powershell
python -m pip install ruff
git config core.hooksPath .githooks
```

Run the checks:

```powershell
python -m unittest discover -s tests -t .
python -m ruff check .
```

Run the example:

```powershell
python -m src Ada
```

## What is in this template

| File | Purpose |
|---|---|
| [SPEC.md](SPEC.md) | What the project does and why: numbered requirements, each linked to its tests. |
| [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) | How it is built: modules, data and flow. |
| [docs/GUIDE.md](docs/GUIDE.md) | Why the template works this way, and how to work in it with Claude Code. |
| [DESIGN.md](DESIGN.md) | Visual design decisions (fonts, colors, components) and the accessibility baseline. |
| [CLAUDE.md](CLAUDE.md) | Working rules for Claude Code and other AI agents. |
| [AGENTS.md](AGENTS.md) | Pointer for non-Claude agents to read [CLAUDE.md](CLAUDE.md). |
| [CHANGELOG.md](CHANGELOG.md) | Dated record of every change and why it was made. |
| [src/greeting.py](src/greeting.py), [src/\_\_main\_\_.py](src/__main__.py) | A tiny worked example of requirements, their code and their tests. |
| [tests/test_greeting.py](tests/test_greeting.py) | Tests for the example. |
| [tests/test_spec_docs.py](tests/test_spec_docs.py) | Checks that requirements are unique and traced to tests, and that the docs link correctly. |
| [.githooks/pre-commit](.githooks/pre-commit) | Blocks a commit unless the tests and the linter pass. |
| [.github/pull_request_template.md](.github/pull_request_template.md) | Asks every pull request for the requirement IDs and changed tests. |
| [.github/workflows/ci.yml](.github/workflows/ci.yml) | CI: lint, tests and a secret scan on every pull request. |
| [ruff.toml](ruff.toml) | Linter settings. |
| [.gitignore](.gitignore), [.gitattributes](.gitattributes), [.editorconfig](.editorconfig) | Keep git clean on Windows and macOS. |
| [LICENSE](LICENSE) | MIT license for the template itself. |

## Starting a new project from it

1. **Create the repo** with GitHub's "Use this template" button (or copy the folder), then
   replace "Project name" in [SPEC.md](SPEC.md) and [CLAUDE.md](CLAUDE.md), and this README's
   title and status. Run the two quick-start setup commands.
2. **Get interviewed first.** Ask Claude: "Interview me about this project before you plan
   anything." It covers users and goal, scope, security and privacy, data, look and feel, and
   non-functional needs.
3. **Rewrite [SPEC.md](SPEC.md) as version 0** from your answers: purpose, goals, non-goals,
   actors, flows, numbered requirements, and known gaps. Keep it readable in one sitting.
4. **Fill in [DESIGN.md](DESIGN.md)** when the project has a screen. Until then, leave it as
   is; it still serves as the place to record decisions.
5. **Delete the example.** Remove [src/greeting.py](src/greeting.py),
   [src/\_\_main\_\_.py](src/__main__.py), [tests/test_greeting.py](tests/test_greeting.py)
   and the `EX-` requirements, then write your own first requirement and its test. Keep the
   `DOC-` requirements and the docs test.
6. **Open the spec as its own pull request** and review it before any code.
7. **Decide on a license** for your project. The [LICENSE](LICENSE) here covers the template;
   replace or remove it to suit your project.

If your repo belongs to a GitHub organization (not a personal account), the gitleaks secret
scan needs a free `GITLEAKS_LICENSE` repository secret from gitleaks.io, or the `secret-scan`
job fails.

## How the pieces fit together

- **Spec first.** [SPEC.md](SPEC.md) states what must be true. Every requirement names the tests
  that check it, so an untested requirement is visible.
- **Docs stay honest.** [tests/test_spec_docs.py](tests/test_spec_docs.py) fails when a
  requirement ID is duplicated or has no "Verified by:" line, a cited test file is missing, a
  link is broken, or a repo file is mentioned without a link.
- **Changes are recorded.** [CHANGELOG.md](CHANGELOG.md) gets an entry for every change,
  including docs-only changes and refactors that skip the spec.
- **Automation backs up discipline.** The pre-commit hook stops red commits locally; CI runs
  lint, tests and a secret scan on every pull request. Only a person merges.
- **Personal and runtime data stay out of git.** They go in `data/`, which is ignored.

### Language note

The template assumes Python with the standard-library `unittest` and the `ruff` linter, so it
needs no third-party test framework. For another language, keep the same structure and change
the commands in [CLAUDE.md](CLAUDE.md), [AGENTS.md](AGENTS.md), the
[pre-commit hook](.githooks/pre-commit) and the [CI workflow](.github/workflows/ci.yml).

## License

[MIT](LICENSE).
