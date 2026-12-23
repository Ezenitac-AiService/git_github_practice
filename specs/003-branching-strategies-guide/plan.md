# Implementation Plan: Step-by-Step Branching Strategies Practice Guide (Unit 3)

**Branch**: `003-branching-strategies-guide` | **Date**: 2026-12-08 | **Spec**: [spec.md](file:///home/silverwoods/DEV/CODE/python/22_git/specs/003-branching-strategies-guide/spec.md)

**Input**: Feature specification from `/specs/003-branching-strategies-guide/spec.md`

## Summary

Create a single consolidated, beginner-friendly Korean Markdown practice guide
at `docs/branching-strategies-guide.md` (Unit 3, building on Unit 1
`docs/git-practice-guide.md` and Unit 2 `docs/github-practice-guide.md`)
covering GitHub Flow, Git Flow, Trunk-Based Development (conceptual comparison),
`git stash`, `git rebase main` (excluding `git rebase -i`), `git cherry-pick`,
and a 4-scenario Panic Escape & Troubleshooting Guide across 17 sequential
steps in a standalone local practice repository. Verify using Python `unittest`
suites enforcing GFM/CommonMark rendering rules, structural completeness, and
real end-to-end `git` CLI execution.

## Technical Context

**Language/Version**: Markdown (GFM / CommonMark) for learner guide; Python 3.14.8 (standard library) for automated validation tests; Git 2.55.0 (target: Git 2.23+)

**Primary Dependencies**: None beyond standard Python 3 (`unittest`, `subprocess`, `tempfile`, `re`, `pathlib`) and local `git` CLI

**Storage**: Static Markdown file (`docs/branching-strategies-guide.md`); ephemeral temporary directories during test execution

**Testing**: Python `unittest` (`tests/test_markdown_gfm.py`, `tests/test_branching_guide_structure.py`, `tests/test_branching_steps_e2e.py`)

**Target Platform**: Cross-platform POSIX shell (Windows Git Bash, macOS Terminal, Linux Bash) and GitHub web Markdown renderer

**Project Type**: Educational curriculum documentation + automated verification test suite

**Performance Goals**: Full repository test suite (`python3 -m unittest discover -s tests -v`) completes in under 5 seconds locally

**Constraints**: Strict GFM/CommonMark compliance per Constitution Principle V; zero external Python packages; zero host `~/.gitconfig` mutation; no live network/GitHub account required for Unit 3 exercises; no `git rebase -i` in hands-on steps

**Scale/Scope**: 1 consolidated Markdown guide (17 sequential steps + 4 troubleshooting scenarios) and 2 new test modules (reusing `tests/test_markdown_gfm.py` and `run_git`)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **Principle I (Target Audience & Pedagogical Clarity)**: PASS — Unit 3 completes the 3-unit curriculum for high school graduate+ non-CS vocational trainees with 17 sequential steps, plain-Korean glossary, and gradual difficulty (excluding `rebase -i`).
- **Principle II (Evidence-Based Decisions — NON-NEGOTIABLE)**: PASS — Grounded in `git-scm.com` Pro Git Chapters 3 & 7 and official branching strategy references (`--squash` + `-D`, `tag -a`, `stash -u`, `--force-with-lease`).
- **Principle III (Authentic Implementation — NON-NEGOTIABLE)**: PASS — E2E tests execute real `git` CLI commands in `tempfile.TemporaryDirectory()` with isolated `GIT_CONFIG_GLOBAL` and zero mocked CLI output.
- **Principle IV (Pragmatic TDD)**: PASS — Red-first tests (`tests/test_branching_guide_structure.py`, `tests/test_branching_steps_e2e.py`) will be written before authoring `docs/branching-strategies-guide.md`.
- **Principle V (Multilingual & Pedagogical Code Standards)**: PASS — Specs/plans/tasks/identifiers in English; learner guide, user communication, and test comments in Korean; shared GFM lint (`tests/test_markdown_gfm.py`) automatically enforces `docs/*.md`.
- **Post-Phase 1 Re-Check**: PASS — `research.md`, `data-model.md`, and `quickstart.md` align with all constitutional principles with zero violations.

## Project Structure

### Documentation (this feature)

```text
specs/003-branching-strategies-guide/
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
├── github-practice-guide.md         # Unit 2 (existing)
└── branching-strategies-guide.md    # Unit 3 (new 17-step Korean branching guide)

tests/
├── test_markdown_gfm.py             # Shared GFM lint (auto-checks all docs/*.md)
├── test_branching_guide_structure.py # Unit 3 17-step & safety-guard checks
└── test_branching_steps_e2e.py      # Real git CLI E2E checks for Unit 3
```

**Structure Decision**: Place the Unit 3 learner guide at `docs/branching-strategies-guide.md` alongside Units 1 and 2, leverage `tests/test_markdown_gfm.py` without modification, and add Unit 3 structure and real `git` E2E test modules under `tests/`.

## Complexity Tracking

No constitutional violations require justification.
