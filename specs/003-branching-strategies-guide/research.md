# Research: Step-by-Step Branching Strategies Practice Guide (Unit 3)

**Feature**: `003-branching-strategies-guide` | **Date**: 2026-12-08

## 1. Strategy Comparison & Pedagogical Sequencing

- **Decision**: Structure `docs/branching-strategies-guide.md` as 17 sequential single-concept steps across 3 parts (Part 1: Strategy Comparison & GitHub Flow Merge Modes; Part 2: Git Flow Lifecycle with Annotated Tags; Part 3: `stash`, `rebase`, and `cherry-pick`), followed by a 4-scenario Panic Escape & Troubleshooting Guide.
- **Rationale**:
  - Grounded in `git-scm.com` Pro Git Chapters 3 & 7 and official branching workflow guides:
    - **GitHub Flow** is the recommended starting point for beginners and continuous-deployment web projects.
    - **Git Flow** (`main`, `develop`, `feature/*`, `release/*`, `hotfix/*`) teaches structured versioned releases and why `release/*` and `hotfix/*` merge back into both `main` and `develop`.
    - **Trunk-Based Development (TBD)** requires mature CI/CD and feature flags, so it is taught conceptually in Step 1's comparison table without hands-on labs.
  - Matching the 17-step cadence of Units 1 and 2 keeps lesson pacing consistent.
- **Alternatives considered**:
  - Including `git rebase -i` (interactive rebase) in hands-on steps (rejected during `/speckit-clarify` because Vim-based `pick`/`squash` editing adds excessive cognitive load for non-CS trainees when `git merge --squash` already teaches commit squashing).

## 2. Technical Accuracy Safeguards (`git-scm.com`)

- **`git merge --squash`**: Stages squashed changes without auto-committing (requires `git commit`) and leaves no second parent pointer, so `git branch -d` fails with `not fully merged` and requires `git branch -D`.
- **`git tag -a`**: Annotated tags (`git tag -a v1.0.0 -m "..."`) store tagger identity, date, and release message as full Git objects (recommended over lightweight tags), and require explicit pushing (`git push origin v1.0.0` or `--tags`) when used with remotes.
- **`git stash -u`**: Default `git stash` ignores untracked files; `-u` (`--include-untracked`) includes newly created files safely.
- **`git rebase main`**: Only practiced on local-only unpushed branches, preceded by the **Golden Rule of Rebasing** warning (and conceptual `--force-with-lease` note).

## 3. Verification Strategy (Constitution Principles III, IV, V)

- **Decision**: Reuse `tests/test_markdown_gfm.py` automatically (it already scans all `docs/*.md`), add `tests/test_branching_guide_structure.py` for 17-step and safety-guard checks, and add `tests/test_branching_steps_e2e.py` executing real `git` CLI workflows in `tempfile.TemporaryDirectory()` with isolated `GIT_CONFIG_GLOBAL` (reusing `run_git` from `tests/test_git_steps_e2e.py`).
- **Rationale**: Zero duplicated GFM lint logic, zero external dependencies, and 100% authentic `git` execution covering `--no-ff`, `--squash` + `-D`, Git Flow branches + `tag -a`, `stash -u` / `pop`, `rebase`, `cherry-pick`, and `--abort` / `reflog` / `stash drop` recovery.
