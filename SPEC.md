# Project name: specification

**This file is the source of truth for what this project does and why.** Every change to
behavior starts here: update the requirement (or add one) in the same pull request as the
code, and name the requirement IDs you touched in the PR description. Code that disagrees
with this spec is a bug in one of the two; decide which, and fix it explicitly.

- **What changed recently, including changes that didn't touch this spec:** [CHANGELOG.md](CHANGELOG.md).
  Check it first if the code looks different from what this spec describes.
- **How it is built** (modules, data, run flow): [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).
- **How to use it** (setup, commands): [README.md](README.md).
- **Repo rules for contributors and AI agents:** [CLAUDE.md](CLAUDE.md).
- **Visual design and accessibility decisions:** [DESIGN.md](DESIGN.md).

Requirements are numbered (for example [`EX-1`](#41-greeting), [`SEC-1`](#5-security-and-privacy))
and normative: "must" is a requirement, "may" is a permission. Each requirement names the
tests that verify it.

**Contents**

1. [Purpose](#1-purpose): [goals](#goals) · [non-goals](#non-goals)
2. [Actors](#2-actors)
3. [Core flows](#3-core-flows)
4. [Requirements](#4-requirements): [greeting](#41-greeting)
5. [Security and privacy](#5-security-and-privacy)
6. [Non-functional requirements](#6-non-functional-requirements)
7. [Known gaps and open questions](#7-known-gaps-and-open-questions)
8. [Changing this spec](#8-changing-this-spec)

## 1. Purpose

One paragraph: who this is for and the problem it solves. Replace this example text.

Example: a small command-line tool that greets people by name, so a new user can see the
spec-driven workflow end to end.

### Goals

1. The first goal, stated as an outcome a user would notice.
2. The second goal.

### Non-goals

Things this project deliberately will not do. Writing these down stops scope creep.

- A web interface (not in version 1).
- Accounts or logins.

## 2. Actors

| Actor | Responsibility |
|---|---|
| **User** | Runs the program and reads its output. |
| **Maintainer** | Reviews and merges changes. |

## 3. Core flows

1. The user runs the program with a name.
2. The program prints a greeting.
3. If the name is blank, the program prints an error and exits without a greeting.

## 4. Requirements

Write each requirement as a testable "must" statement. Cover failure and edge behavior, not
only the happy path. Name the test that verifies it; a requirement with no test is a wish.

### 4.1 Greeting

- **EX-1 Greeting uses the name.** `greet("Ada")` must return `Hello, Ada!`. Surrounding
  whitespace is trimmed first, so `greet("  Ada ")` returns the same text.
  Verified by: [`test_greeting`](tests/test_greeting.py).
- **EX-2 Blank names are refused.** `greet("")` and `greet("   ")` must raise `ValueError`
  and must not return a greeting.
  Verified by: [`test_greeting`](tests/test_greeting.py).

## 5. Security and privacy

- **SEC-1 No secrets or personal data in git.** Keys, tokens, passwords and personal data
  must never be committed. Runtime data lives in the gitignored `data/` folder. CI runs a
  secret scan on every pull request.
  Verified by: the `secret-scan` job in [ci.yml](.github/workflows/ci.yml) (not a unit test).
- **SEC-2 Settings are not hardcoded.** Tunable values live in one config file, not in
  scattered constants.
  Verified by: review in the pull request (no unit test yet).

## 6. Non-functional requirements

- **Accessibility:** user-facing output meets WCAG 2.2 Level AA, as recorded in
  [DESIGN.md](DESIGN.md). Delete this line if the project has no user interface.
- **Cost:** the project must run without paid services unless a requirement says otherwise.
- **Platforms:** the project runs on Windows, macOS and Linux with the versions listed in
  [README.md](README.md).

## 7. Known gaps and open questions

It is fine to ship with unknowns, as long as they are written down.

- Open question: should the greeting be translated? Not decided.

## 8. Changing this spec

1. **Spec first.** Write or edit the requirement, and read that diff before anything else.
2. **Tests next**, one per acceptance criterion, named or commented with the requirement ID.
3. **Then code**, until the tests pass.
4. **The pull request lists** the requirement IDs it adds, changes or removes.
5. **After the merge, the spec is true.** Edit requirements in place; never append
   "revisions". If code and spec disagree, decide which is wrong and fix that one on purpose.

**No behavior change, no spec change.** Docs-only changes and refactors skip this file but add
a [CHANGELOG.md](CHANGELOG.md) entry with the date, what changed, and why.
