# Architecture

How the project is built: modules, data and flow. The behavior it must have is in
[SPEC.md](../SPEC.md); this file explains the structure that delivers it.

**Related docs:** [SPEC.md](../SPEC.md) · [README.md](../README.md) · [CLAUDE.md](../CLAUDE.md) · [DESIGN.md](../DESIGN.md) · [CHANGELOG.md](../CHANGELOG.md)

**Contents**

1. [Modules](#1-modules)
2. [Data](#2-data)
3. [Run flow](#3-run-flow)

## 1. Modules

| Module | Job | Satisfies |
|---|---|---|
| [`greeting.py`](../src/greeting.py) | Builds the greeting and refuses blank names. | `EX-1`, `EX-2` |

Keep each module to one job. When a module starts doing two things, split it.

## 2. Data

- No stored data in version 1.
- Anything the program writes at runtime goes under `data/`, which git ignores.

## 3. Run flow

1. The entry point reads the name.
2. [`greeting.py`](../src/greeting.py) validates and returns the greeting.
3. The result is printed. Errors go to the user as plain text, never as a stack trace.

Replace these sections with the real structure as the project grows. Delete anything that
does not apply yet; a short accurate file beats a long guessed one.
