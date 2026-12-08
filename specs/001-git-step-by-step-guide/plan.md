# Implementation Plan: Step-by-Step Git Practice Guide

**Branch**: `001-git-step-by-step-guide` | **Date**: 2026-12-07 | **Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/22_git/specs/001-git-step-by-step-guide/spec.md)

**Input**: Feature specification from `/specs/001-git-step-by-step-guide/spec.md`

## Summary

Create a single consolidated, beginner-friendly Korean Markdown practice guide
at `docs/git-practice-guide.md` covering all 14 topics from `git.txt` plus 3
essential Pro Git Chapter 2 steps (dedicated practice directory creation,
`git diff`, and `git commit --amend`), renumbered sequentially as 17 steps,
accompanied by a 4-scenario Panic Escape & Troubleshooting Guide and a
conceptual Next-Steps Preview table. Verify the guide with Python `unittest`
suites that enforce GitHub Flavored Markdown (GFM) rendering rules, structural
completeness, and real end-to-end `git` execution in isolated temporary
directories.

## Technical Context

**Language/Version**: Markdown (GFM / CommonMark) for learner guide; Python 3.14.8 (standard library) for automated validation tests; Git 2.55.0 (target: Git 2.23+)

**Primary Dependencies**: None beyond standard Python 3 (`unittest`, `subprocess`, `tempfile`, `re`, `pathlib`) and local `git` CLI

**Storage**: Static Markdown file (`docs/git-practice-guide.md`); ephemeral temporary directories during test execution

**Testing**: Python `unittest` (`tests/test_markdown_gfm.py`, `tests/test_guide_structure.py`, `tests/test_git_steps_e2e.py`)

**Target Platform**: Cross-platform POSIX shell (Windows Git Bash, macOS Terminal, Linux Bash) and GitHub web Markdown renderer

**Project Type**: Educational curriculum documentation + automated verification test suite

**Performance Goals**: Full validation suite (`python3 -m unittest discover -s tests -v`) completes in under 5 seconds locally

**Constraints**: Strict GFM/CommonMark compliance per Constitution Principle V; zero external Python packages required; zero host `~/.gitconfig` mutation during tests; no CS jargon without plain-Korean inline explanation

**Scale/Scope**: 1 consolidated Markdown guide (17 sequential steps + 4 troubleshooting scenarios + 1 conceptual preview table) and 3 automated test modules

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **Principle I (Target Audience & Pedagogical Clarity)**: PASS — Designed for high school graduate+ non-CS vocational trainees with progressive 17-step scaffolding and inline plain-Korean explanations for all technical terms.
- **Principle II (Evidence-Based Decisions — NON-NEGOTIABLE)**: PASS — Curriculum adjustments (`mkdir`, `git diff`, `git commit --amend`) and panic recovery (`Vim` exit, `git reflog`, `detached HEAD`, `git rm --cached`) are grounded in `git-scm.com` Pro Git Chapter 2 and official Git documentation.
- **Principle III (Authentic Implementation — NON-NEGOTIABLE)**: PASS — End-to-end tests execute real `git` CLI commands in `tempfile.TemporaryDirectory()` with no mocked Git output.
- **Principle IV (Pragmatic TDD)**: PASS — Test suites (`tests/*.py`) will be written first (Red) before authoring `docs/git-practice-guide.md` (Green) and refactoring for clarity.
- **Principle V (Multilingual & Pedagogical Code Standards)**: PASS — Specs, plans, and code identifiers are in English; learner guide, user communication, and Python test comments are in accessible Korean; GFM rendering rules are enforced by `tests/test_markdown_gfm.py`.
- **Post-Phase 1 Re-Check**: PASS — `research.md`, `data-model.md`, and `quickstart.md` introduce no constitutional violations or unverified assumptions.

## Project Structure

### Documentation (this feature)

```text
specs/001-git-step-by-step-guide/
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
└── git-practice-guide.md        # Consolidated 17-step Korean Git lab guide

tests/
├── test_markdown_gfm.py         # GFM/CommonMark lint checks (Principle V)
├── test_guide_structure.py      # 17 steps, troubleshooting, and preview table checks
└── test_git_steps_e2e.py        # Real git CLI execution across all 17 steps & recovery
```

**Structure Decision**: Place the learner-facing guide at `docs/git-practice-guide.md` (matching Constitution Principle V's `docs/*.md` convention while keeping the repository root uncluttered) and place automated verification suites under `tests/` using Python's built-in `unittest` framework.

## Complexity Tracking

No constitutional violations require justification.
