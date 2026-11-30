# AGENTS.md

Instructions for any AI coding agent (Codex, Cursor, Copilot, Gemini, Claude, and others)
working in this repository.

**Read [CLAUDE.md](CLAUDE.md) before making any change and follow it.** It is the single source
of truth for this repo's rules, so they are kept there rather than repeated here.

This project is spec-driven: [SPEC.md](SPEC.md) holds the requirements and
[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) the design. Read both before changing behavior, and
change [SPEC.md](SPEC.md) first.

Quick reference (details are in [CLAUDE.md](CLAUDE.md)):

- Lint: `python -m ruff check .`
- Tests: `python -m unittest discover -s tests -t .` (both must pass before every commit)
- New project: interview the user and draft [SPEC.md](SPEC.md) before any code.
- Never merge, force-push or skip hooks. Humans merge.
- No secrets or personal data in code, tests or git history. Runtime output goes in `data/`.
- Visual design decisions live in [DESIGN.md](DESIGN.md); read it before any UI work.
