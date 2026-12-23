# Data Model: Step-by-Step Branching Strategies Practice Guide (Unit 3)

**Feature**: `003-branching-strategies-guide` | **Date**: 2026-12-08

## Entities

### 1. BranchingGuide (`docs/branching-strategies-guide.md`)

- **Purpose**: Single consolidated Korean Markdown guide for Unit 3 (Branching Strategies).
- **Required Sections**:
  1. **Title & Introduction**: Unit 3 positioning (building on Units 1 and 2), prerequisites (Git 2.23+, POSIX shell).
  2. **Practice Steps (`1` through `17`)**: Ordered progressive units across 3 parts (Strategy Comparison & GitHub Flow, Git Flow Lifecycle, `stash`/`rebase`/`cherry-pick`).
  3. **Panic Escape & Troubleshooting Guide**: 4 crisis scenarios (`rebase --abort`/`--continue`, accidental rebase recovery via `git reflog`, `stash pop` conflict + `git stash drop`, `cherry-pick --abort`/`--continue`).

### 2. BranchingPracticeStep (17 instances inside `BranchingGuide`)

- **Fields**:
  - `step_number`: Integer `1..17` (strictly sequential)
  - `title`: Korean descriptive title
  - `objective`: Plain-Korean explanation of why the step is needed
  - `inline_glossary` (optional): Plain-Korean definitions of Unit 3 terms (`GitHub Flow`, `Git Flow`, `Trunk-Based Development`, `develop`, `release`, `hotfix`, `fast-forward`, `squash`, `stash`, `rebase`, `cherry-pick`, `tag`)
  - `commands`: Runnable POSIX/Git commands (or strategy comparison table in Step 1 / summary in Step 17)
  - `expected_observation`: Expected terminal output or graph state
  - `checkpoint`: Self-check confirmation before advancing
- **Validation Rules**:
  - Step 4 MUST explain that `git merge --squash` requires a manual `git commit` and `git branch -D`.
  - Step 9 MUST use `git tag -a` and note separate tag pushing.
  - Step 11 MUST cover `git stash -u` for untracked files.
  - Step 13 MUST state the **Golden Rule of Rebasing** before Step 14 runs `git rebase main` (and exclude `git rebase -i`).

### 3. MultiBranchRepoState (Runtime state in E2E tests)

- **Location**: Standalone local repository `branch-lab/` inside `tempfile.TemporaryDirectory()`.
- **State Transitions**:
  1. `GitHub Flow`: `main` → `feature/*` → `--no-ff` merge vs. `--squash` + `commit` + `branch -D`
  2. `Git Flow`: `main` + `develop` → `feature/*` → `develop` → `release/v1.0.0` → `main` (`tag -a v1.0.0`) + `develop` → `hotfix/v1.0.1` → `main` (`tag -a v1.0.1`) + `develop`
  3. `Support Tools`: dirty tracked + untracked edits → `stash -u` → clean switch → `stash pop` → `rebase main` (linear history) → `cherry-pick <hash>`
  4. `Panic Recovery`: `rebase` conflict → `rebase --abort` & `reflog` lookup; `stash pop` conflict → resolve + `stash drop`; `cherry-pick` conflict → `cherry-pick --abort`
