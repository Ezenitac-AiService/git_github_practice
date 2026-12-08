# Quickstart Validation Guide: Step-by-Step Branching Strategies Practice Guide (Unit 3)

**Feature**: `003-branching-strategies-guide` | **Date**: 2026-12-08

## Prerequisites

- Git `2.23+` installed (`git --version`)
- Python `3.10+` installed (`python3 --version`)
- POSIX-compatible shell (Linux/macOS Terminal or Windows Git Bash)

## Validation Scenarios

### 1. Markdown GFM & Structure Validation

Verify `docs/branching-strategies-guide.md` passes shared GFM/CommonMark lint rules and contains all 17 steps, required safety warnings, and the 4-scenario Panic Escape Guide:

```bash
python3 -m unittest tests/test_markdown_gfm.py tests/test_branching_guide_structure.py -v
```

**Expected Outcome**: All tests pass with 0 GFM violations and 17/17 steps verified.

### 2. Real Git Multi-Branch & Recovery E2E Verification

Run the automated end-to-end suite executing real `git` CLI commands in an isolated temporary repository:

```bash
python3 -m unittest tests/test_branching_steps_e2e.py -v
```

**Expected Outcome**: GitHub Flow (`--no-ff` & `--squash` + `-D`), Git Flow (`develop`, `feature/*`, `release/*` + `tag -a`, `hotfix/*`), `stash -u` / `pop`, `rebase main`, `cherry-pick`, and all 4 panic-recovery flows pass.

### 3. Full Repository Verification Run

```bash
python3 -m unittest discover -s tests -v
```

**Expected Outcome**: `OK` across all Unit 1, Unit 2, and Unit 3 test suites.
