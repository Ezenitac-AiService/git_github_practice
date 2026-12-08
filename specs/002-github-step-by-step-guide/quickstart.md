# Quickstart Validation Guide: Step-by-Step GitHub & Collaboration Practice Guide

**Feature**: `002-github-step-by-step-guide` | **Date**: 2026-12-08

## Prerequisites

- Git `2.23+` installed (`git --version`)
- Python `3.10+` installed (`python3 --version`)
- POSIX-compatible shell (Linux/macOS Terminal or Windows Git Bash)

## Validation Scenarios

### 1. Markdown GFM & Structure Validation

Verify `docs/github-practice-guide.md` passes all GFM/CommonMark lint rules and contains all 17 steps, required safety guards, the 4-scenario Panic Escape Guide, and the Unit 3 Branching Strategies preview table:

```bash
python3 -m unittest tests/test_markdown_gfm.py tests/test_github_guide_structure.py -v
```

**Expected Outcome**: All tests pass with 0 GFM violations and 17/17 steps verified.

### 2. Real Git Bare-Remote End-to-End Verification

Run the automated end-to-end suite using real `git` CLI subprocesses and local `git init --bare` remotes (with isolated `GIT_CONFIG_GLOBAL`):

```bash
python3 -m unittest tests/test_github_steps_e2e.py -v
```

**Expected Outcome**: Remote setup, `ex02` init+push, `clone`, `remote -v`/`remove`/`add`, `pull`→`push`, feature branch `switch`/`push`/merge/`branch -d`, non-fast-forward rejection, `<<<<<<<` conflict resolution, and accidental `main` commit rescue all pass.

### 3. Full Repository Verification Run

```bash
python3 -m unittest discover -s tests -v
```

**Expected Outcome**: `OK` across both Unit 1 (`docs/git-practice-guide.md`) and Unit 2 (`docs/github-practice-guide.md`) test suites.
