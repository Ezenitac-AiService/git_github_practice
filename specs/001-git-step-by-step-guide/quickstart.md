# Quickstart Validation Guide: Step-by-Step Git Practice Guide

**Feature**: `001-git-step-by-step-guide` | **Date**: 2026-12-07

## Prerequisites

- Git `2.23+` installed (`git --version`)
- Python `3.10+` installed (`python3 --version`)
- POSIX-compatible shell (Linux/macOS Terminal or Windows Git Bash)

## Validation Scenarios

### 1. Markdown GFM & Structure Validation

Verify that `docs/git-practice-guide.md` renders cleanly under GitHub Flavored Markdown rules and contains all 17 steps, the Panic Escape & Troubleshooting Guide, and the Next-Steps Preview table:

```bash
python3 -m unittest tests/test_markdown_gfm.py tests/test_guide_structure.py -v
```

**Expected Outcome**: All test cases pass with 0 GFM defects (0 broken list code fences, 0 `*{3,}` markers, 0 broken `punctuation + ** + Korean particle` sequences) and 17/17 steps verified.

### 2. Real Git End-to-End Lab Verification

Run the automated end-to-end lab test suite in an isolated temporary directory (with isolated `GIT_CONFIG_GLOBAL` so host Git configuration is untouched):

```bash
python3 -m unittest tests/test_git_steps_e2e.py -v
```

**Expected Outcome**: All 17-step workflows (`config`, `init`, `01.txt` create/add/commit, `diff`, `amend`, `log`, `reset --soft`, `reset --hard` + `reflog` recovery, `restore --staged`, `restore`, `.gitignore` exclusion, `git rm --cached`) execute cleanly against real `git` and pass all state assertions.

### 3. Full Verification Run

```bash
python3 -m unittest discover -s tests -v
```

**Expected Outcome**: `OK` with all unit/lint and E2E integration tests passing.
