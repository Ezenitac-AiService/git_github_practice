# Implementation Plan: Step-by-Step GitHub & Collaboration Practice Guide

**Branch**: `002-github-step-by-step-guide` | **Date**: 2026-12-08 | **Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/22_git/specs/002-github-step-by-step-guide/spec.md)

**Input**: Feature specification from `/specs/002-github-step-by-step-guide/spec.md`

## Summary

Create a single consolidated, beginner-friendly Korean Markdown practice guide
at `docs/github-practice-guide.md` (Unit 2, following Unit 1
`docs/git-practice-guide.md`) covering all remote repository and collaboration
topics from `23_github/github.md` and `23_github/협업.md`, decomposed into
17 sequential single-concept steps, plus a 4-scenario Panic Escape &
Troubleshooting Guide and a conceptual Unit 3 (Branching Strategies) preview
table. Verify the guide using Python `unittest` suites enforcing GFM/CommonMark
rendering rules, structural completeness, and real end-to-end `git` CLI
execution against local bare repositories (`git init --bare`).

## Technical Context

**Language/Version**: Markdown (GFM / CommonMark) for learner guide; Python 3.14.8 (standard library) for automated validation tests; Git 2.55.0 (target: Git 2.23+)

**Primary Dependencies**: None beyond standard Python 3 (`unittest`, `subprocess`, `tempfile`, `re`, `pathlib`) and local `git` CLI

**Storage**: Static Markdown file (`docs/github-practice-guide.md`); ephemeral temporary directories and bare Git repositories during test execution

**Testing**: Python `unittest` (`tests/test_markdown_gfm.py`, `tests/test_github_guide_structure.py`, `tests/test_github_steps_e2e.py`)

**Target Platform**: Cross-platform POSIX shell (Windows Git Bash, macOS Terminal, Linux Bash) and GitHub web Markdown renderer

**Project Type**: Educational curriculum documentation + automated verification test suite

**Performance Goals**: Full repository test suite (`python3 -m unittest discover -s tests -v`) completes in under 5 seconds locally

**Constraints**: Strict GFM/CommonMark compliance per Constitution Principle V; zero external Python packages; zero host `~/.gitconfig` mutation; no `*.png` image references (`.gitignore` excludes `*.png`); no live GitHub credentials required for deterministic tests

**Scale/Scope**: 1 consolidated Markdown guide (17 sequential steps + 4 troubleshooting scenarios + 1 Unit 3 preview table), 2 new test modules, and 1 shared GFM lint update

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **Principle I (Target Audience & Pedagogical Clarity)**: PASS — Unit 2 builds progressively on Unit 1 for high school graduate+ non-CS vocational trainees with 17 single-concept steps, solo/paired paths, and inline plain-Korean explanations.
- **Principle II (Evidence-Based Decisions — NON-NEGOTIABLE)**: PASS — Grounded in `docs.github.com` (HTTPS GCM/PAT auth, GitHub Flow, conflict markers) and `23_github/github.md` + `협업.md`.
- **Principle III (Authentic Implementation — NON-NEGOTIABLE)**: PASS — E2E tests run real `git` CLI commands against real local bare repositories (`git init --bare`) with isolated `GIT_CONFIG_GLOBAL` and zero mocked CLI output.
- **Principle IV (Pragmatic TDD)**: PASS — Red-first tests (`tests/test_github_guide_structure.py`, `tests/test_github_steps_e2e.py`) will be written before authoring `docs/github-practice-guide.md`.
- **Principle V (Multilingual & Pedagogical Code Standards)**: PASS — Specs/plans/tasks/identifiers in English; learner guide, user communication, and test comments in Korean; shared GFM lint (`tests/test_markdown_gfm.py`) enforced on `docs/*.md`.
- **Post-Phase 1 Re-Check**: PASS — `research.md`, `data-model.md`, and `quickstart.md` align with all constitutional principles with zero violations.

## Project Structure

### Documentation (this feature)

```text
specs/002-github-step-by-step-guide/
├── plan.md              # This file (/speckit-plan command output)
├── research.md          # Phase 0 output (/speckit-plan command)
├── data-model.md        # Phase 1 output (/speckit-plan command)
├── quickstart.md        # Phase 1 output (/speckit-plan command)
└── tasks.md             # Phase 2 output (/speckit-tasks command - NOT created by /speckit-plan)
```

*Note: `contracts/` is omitted because this feature produces a static Markdown curriculum guide with local validation tests rather than an external API, library interface, or CLI service.*

### Source Code (repository root)

```text
docs/
├── git-practice-guide.md            # Unit 1 (existing)
└── github-practice-guide.md         # Unit 2 (new 17-step Korean GitHub lab guide)

tests/
├── test_markdown_gfm.py             # Shared GFM lint updated to validate all docs/*.md
├── test_guide_structure.py          # Unit 1 structure checks (existing)
├── test_git_steps_e2e.py            # Unit 1 E2E checks (existing)
├── test_github_guide_structure.py   # Unit 2 17-step, safety-guard, & preview checks
└── test_github_steps_e2e.py         # Real git CLI + bare-remote E2E checks for Unit 2
```

**Structure Decision**: Place the Unit 2 learner guide alongside Unit 1 at `docs/github-practice-guide.md`, extend `tests/test_markdown_gfm.py` to lint all `docs/*.md` without duplicating lint logic, and add Unit 2 structure and bare-remote E2E test modules under `tests/`.

## Complexity Tracking

No constitutional violations require justification.
