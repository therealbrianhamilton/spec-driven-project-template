# Architecture

How the project is built: modules, data and flow. The behavior it must have is in
[SPEC.md](../SPEC.md); this file explains the structure that delivers it.

**Related docs:** [SPEC.md](../SPEC.md) · [README.md](../README.md) · [CLAUDE.md](../CLAUDE.md) · [DESIGN.md](../DESIGN.md) · [CHANGELOG.md](../CHANGELOG.md) · [GUIDE.md](GUIDE.md)

**Contents**

1. [Modules](#1-modules)
2. [Data](#2-data)
3. [Run flow](#3-run-flow)

## 1. Modules

| Module | Job | Satisfies |
|---|---|---|
| [`greeting.py`](../src/greeting.py) | Builds the greeting and refuses blank names. | `EX-1`, `EX-2` |
| [`__main__.py`](../src/__main__.py) | Command-line entry point: reads the name, prints the greeting or a one-line error, sets the exit status. | `EX-3` |

Keep each module to one job. When a module starts doing two things, split it.

## 2. Data

- No stored data in version 1.
- Anything the program writes at runtime goes under `data/`, which git ignores.

## 3. Run flow

1. [`__main__.py`](../src/__main__.py) reads the name from the command line
   (`python -m src Ada`).
2. [`greeting.py`](../src/greeting.py) validates and returns the greeting.
3. The result is printed with exit status 0. A blank or missing name prints a one-line error
   to standard error, never a stack trace, with exit status 2.

The entry point takes its output streams as arguments, so tests check its output without
running a subprocess.

Replace these sections with the real structure as the project grows. Delete anything that
does not apply yet; a short accurate file beats a long guessed one.
