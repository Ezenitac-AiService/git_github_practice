# Data Model: Step-by-Step Git Practice Guide

**Feature**: `001-git-step-by-step-guide` | **Date**: 2026-12-07

## Entities

### 1. PracticeGuide (`docs/git-practice-guide.md`)

- **Purpose**: Single consolidated Korean Markdown curriculum document for non-CS vocational trainees.
- **Required Sections**:
  1. **Title & Introduction**: Target audience, learning goals, prerequisites (Git 2.23+, POSIX shell: Git Bash / macOS / Linux Terminal).
  2. **Practice Steps (`1` through `17`)**: Ordered progressive units covering `git.txt` (14 topics) + Pro Git Ch. 2 (3 additions).
  3. **Panic Escape & Troubleshooting Guide**: 4 crisis-recovery scenarios (`Vim` escape, `git reset --hard` recovery via `git reflog`, `detached HEAD` exit, `git rm --cached` for `.gitignore` on already-tracked files).
  4. **Next-Steps Preview Table**: Brief one-line conceptual overview of `branch`/`switch`/`merge`, `stash`, `rebase`, `cherry-pick`, and `remote`/`push`/`pull` (no hands-on labs).

### 2. PracticeStep (17 instances inside `PracticeGuide`)

- **Fields**:
  - `step_number`: Integer `1..17`
  - `title`: Korean descriptive title
  - `objective`: 1–2 sentences explaining *why* this step is needed in plain Korean
  - `inline_glossary` (optional): Plain-Korean explanation of newly introduced terms (`repository`, `.git`, `staging area`, `commit`, `hash`, `untracked`, `HEAD`, `reset`, `.gitignore`)
  - `commands`: Runnable POSIX shell / Git command block(s)
  - `expected_observation`: What the trainee should see in terminal output
  - `checkpoint`: Brief self-check confirmation before advancing
- **Validation Rules**:
  - Steps MUST be numbered sequentially `1` to `17` with no skipped numbers.
  - Step 9 (`git.txt` #7) MUST use `git status` (correcting `git statu`).
  - Step 12 (`git.txt` #9) MUST place a prominent data-loss warning before `git reset --hard`.

### 3. PracticeWorkspace (Runtime state during trainee execution & E2E test)

- **Location**: Dedicated directory `git-practice/` (created in Step 2).
- **Files**:
  - `.git/` (created in Step 3 via `git init`)
  - `01.txt` (created in Step 4, modified in Step 8, unstaged/restored in Steps 13–14)
  - `.gitignore` (created in Step 15, verified against sample ignored files/folders in Step 16)
- **State Transitions**:
  1. `Uninitialized` → `Initialized` (`git init`)
  2. `Untracked (01.txt)` → `Staged` (`git add`) → `Committed (#1)` (`git commit`)
  3. `Modified (01.txt)` → `Diff Inspected` (`git diff`) → `Staged` → `Committed (#2)` → `Amended (#2')` (`git commit --amend`)
  4. `Committed (#2')` → `Soft Reset (#1, Staged)` (`git reset --soft`) / `Hard Reset (#1, Clean)` (`git reset --hard`)
  5. `Staged (01.txt)` → `Modified Unstaged` (`git restore --staged`) → `Clean` (`git restore`)
  6. `Untracked (ignored files)` → `Excluded from git status & git add` (`.gitignore`)
