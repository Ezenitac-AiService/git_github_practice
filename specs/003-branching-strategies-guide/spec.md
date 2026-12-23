# Feature Specification: Step-by-Step Branching Strategies Practice Guide (Unit 3)

**Feature Branch**: `003-branching-strategies-guide`

**Created**: 2026-12-08

**Status**: Draft

**Input**: User description: "대단원 3단계 브랜치 전략 실습 교안 작성을 위한 리서치를 진행하고 스펙 작성"

## Clarifications

### Session 2026-12-08

- Q: Should Unit 3 explicitly cover `git merge --squash` manual commit + `git branch -D` behavior, `git stash -u` for untracked files, and `git tag -a` annotated tags with tag push notes? → A: Yes, require all three technical accuracy safeguards in `FR-004` and `FR-005`.
- Q: Should Unit 3 match Units 1 and 2 with a 17-step standalone local practice repository structure and exclude interactive `git rebase -i`? → A: Yes, structure Unit 3 as 17 sequential steps in a standalone local practice repository, practicing `git rebase main` only (excluding `git rebase -i`, and noting `--force-with-lease` conceptually).

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Compare Branching Strategies and Practice GitHub Flow & Git Flow (Priority: P1)

A non-CS vocational trainee (high school graduate or higher) who has completed
Unit 1 (`docs/git-practice-guide.md`) and Unit 2 (`docs/github-practice-guide.md`)
reads a plain-Korean comparison of the three major industry branching strategies
(**GitHub Flow**, **Git Flow**, and **Trunk-Based Development**), understands
when teams choose each model, and practices the core **GitHub Flow** (merge
strategies including standard merge vs. squash merge) and **Git Flow**
(`main` + `develop`, `feature/*`, `release/*` with version tagging, and
`hotfix/*`) workflows step by step.

**Why this priority**: Understanding why and when teams separate `main`,
`develop`, `feature/*`, `release/*`, and `hotfix/*` branches is the core
purpose of Unit 3; without this mental model, advanced commands like `stash`,
`rebase`, and `cherry-pick` lack real-world context.

**Independent Test**: Can be fully tested by following the strategy comparison
and executing the GitHub Flow and Git Flow branching, merging, tagging, and
cleanup exercises in a fresh repository.

**Acceptance Scenarios**:

1. **Given** a trainee who knows basic `main` + single feature-branch PRs from
   Unit 2, **When** they read the strategy comparison section, **Then** they can
   distinguish GitHub Flow, Git Flow, and Trunk-Based Development by branch
   structure, release cadence, and beginner suitability.
2. **Given** a local practice repository, **When** the learner executes the
   GitHub Flow exercise (including `--no-ff` vs. `--squash` merge comparison),
   **Then** they observe the difference between preserving branch history and
   squashing commits into a single commit on `main`.
3. **Given** a repository with `main` and `develop` branches, **When** the
   learner creates and merges `feature/*` into `develop`, cuts `release/*` into
   `main` and `develop` with a version tag, and applies a `hotfix/*` from
   `main` into both `main` and `develop`, **Then** both long-lived branches
   remain synchronized and tagged.

---

### User Story 2 - Handle Interruptions and History Tools (`stash`, `rebase`, `cherry-pick`) (Priority: P2)

A trainee practices the three essential day-to-day branching support tools
highlighted in Unit 2's preview: temporarily shelving uncommitted edits with
`git stash` during an urgent `hotfix` switch, cleaning up local-only branch
commits with `git rebase` while strictly obeying the Golden Rule of Rebasing,
and copying a single targeted commit across branches with `git cherry-pick`.

**Why this priority**: In real team projects, developers are frequently
interrupted mid-task (`stash`), asked to keep PR commits tidy (`rebase`), or
asked to port one bugfix commit to another branch (`cherry-pick`).

**Independent Test**: Can be tested independently by stashing uncommitted edits,
switching branches, popping the stash back, rebasing a local-only feature branch
onto an updated `main`, and cherry-picking a single commit hash onto another
branch.

**Acceptance Scenarios**:

1. **Given** uncommitted modifications in a feature branch and an urgent need
   to switch branches, **When** the learner runs `git stash`, switches
   branches, returns, and runs `git stash pop`, **Then** the working tree
   temporarily becomes clean during the switch and the edits are restored
   afterward.
2. **Given** a local-only feature branch behind an updated `main`, **When** the
   learner runs `git rebase main`, **Then** the feature commits are replayed
   linearly on top of `main` without a merge commit, and the guide explicitly
   warns never to rebase commits already pushed to a shared branch.
3. **Given** a specific bugfix commit on one branch, **When** the learner runs
   `git cherry-pick <commit-hash>` on another branch, **Then** only that single
   commit's changes are applied as a new commit on the target branch.

---

### User Story 3 - Recover Safely from Advanced Branching Panics (Priority: P3)

A trainee encounters high-stress errors unique to Unit 3—such as getting stuck
mid-rebase, accidentally rebasing a pushed branch, hitting a conflict during
`git stash pop`, or hitting a conflict during `git cherry-pick`—and follows a
dedicated Panic Escape & Troubleshooting Guide to abort cleanly or recover lost
commits without panic.

**Why this priority**: `rebase` rewrites commit history and `stash pop` can fail
with conflicts; without explicit `--abort` and `reflog` escape hatches,
beginners risk losing work or corrupting shared branches.

**Independent Test**: Can be tested independently by triggering a rebase conflict
and a cherry-pick conflict, then verifying that `--abort` restores the exact
pre-operation state and that `git reflog` locates pre-rebase commits.

**Acceptance Scenarios**:

1. **Given** a rebase or cherry-pick conflict mid-operation, **When** the
   learner consults the troubleshooting guide, **Then** they find exact commands
   to either abort safely (`git rebase --abort`, `git cherry-pick --abort`) or
   resolve markers and continue (`--continue`).
2. **Given** a `git stash pop` conflict, **When** the learner follows the
   troubleshooting guide, **Then** they learn that Git retains the stash entry
   on conflict and how to resolve markers before cleaning up with
   `git stash drop`.

---

### Edge Cases

- What happens when a learner tries to `git rebase` commits that have already
  been pushed to a shared remote branch? The guide MUST prominently teach the
  **Golden Rule of Rebasing** (never rebase shared/pushed commits) before
  running `git rebase`, and explain `git reflog` recovery if done by mistake.
- What happens when a learner runs `git branch -d` after `git merge --squash`
  and sees `not fully merged`? The guide MUST explain that `--squash` stages
  changes without auto-committing (requiring `git commit`) and leaves no merge
  parent pointer, so `git branch -D` is needed after confirming the squash
  commit.
- What happens when a learner creates a brand-new untracked file and runs
  `git stash` without `-u`? The guide MUST explain that default `git stash`
  ignores untracked files and teach `git stash -u` (`--include-untracked`).
- What happens when a learner thinks Trunk-Based Development (TBD) requires
  direct commits to `main` without safety nets? The guide MUST clarify that
  TBD is presented conceptually as an industry model requiring mature automated
  CI/CD and feature flags, rather than a day-1 beginner hands-on target.
- What happens when a learner encounters Unit 3 jargon (`GitHub Flow`,
  `Git Flow`, `Trunk-Based Development`, `develop`, `release`, `hotfix`,
  `fast-forward`, `squash`, `stash`, `rebase`, `cherry-pick`, `tag`)? Each term
  MUST be explained inline in plain Korean on first use without assuming CS
  theory.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The deliverable MUST be a single consolidated Korean
  learner-facing Markdown guide (Unit 3, building on Unit 1
  `docs/git-practice-guide.md` and Unit 2 `docs/github-practice-guide.md`)
  organized into **17 sequential single-concept steps** executed in a
  standalone local practice repository.
- **FR-002**: Each hands-on step MUST include a clear learning objective,
  plain-Korean inline explanations of new terms, runnable POSIX/Git commands,
  expected observations, and a verification checkpoint.
- **FR-003**: The guide MUST include a clear, non-CS-friendly comparison of
  **GitHub Flow**, **Git Flow**, and **Trunk-Based Development** (covering
  branch structure, release cadence, pros/cons, and when beginners should choose
  each; TBD taught conceptually without requiring external CI/CD infrastructure).
- **FR-004**: The guide MUST provide hands-on steps for **GitHub Flow**
  (comparing `--no-ff` merge vs. `--squash` merge, explicitly explaining that
  `--squash` requires a manual `git commit` and `git branch -D` cleanup) and
  **Git Flow** core lifecycle (`main` + `develop`, `feature/*`, `release/*`
  with annotated `git tag -a` and noting separate tag push, and `hotfix/*`
  merged back into both `main` and `develop`).
- **FR-005**: The guide MUST provide hands-on steps for **`git stash`**
  (`stash`, `stash -u` for untracked files, `stash list`, `stash pop` /
  `apply`), **`git rebase`** (local-only feature branch onto `main` via
  `git rebase main`, excluding interactive `git rebase -i`, with a prominent
  **Golden Rule of Rebasing** warning before the command and noting
  `--force-with-lease` conceptually), and **`git cherry-pick`** (applying a
  single commit hash onto another branch).
- **FR-006**: The guide MUST include a dedicated Panic Escape & Troubleshooting
  section covering: (a) `git rebase --abort` / `--continue`, (b) recovering from
  an accidental rebase via `git reflog`, (c) `git stash pop` conflict handling
  (`git stash drop` after resolving), and (d) `git cherry-pick --abort` /
  `--continue`.
- **FR-007**: The Markdown document MUST comply with GitHub Flavored Markdown
  (GFM / CommonMark) rendering rules defined in Constitution Principle V:
  proper indentation for fenced code blocks inside lists, no `*{3,}` or nested
  emphasis, and `<strong>...</strong>` (or rephrasing) whenever closing bold
  markers follow punctuation and precede a Korean particle or word character.
- **FR-008**: All Git commands, flags, and behaviors in the guide MUST reflect
  authentic, verified Git behavior (Constitution Principles II and III).

### Key Entities

- **Branching Practice Step**: A numbered unit in the Unit 3 guide covering a
  branching strategy concept or command exercise, containing an objective,
  plain-Korean glossary, runnable commands, expected observation, and
  checkpoint.
- **Multi-Branch Repository State**: The trainee's practice repository containing
  long-lived branches (`main`, `develop`), short-lived topic branches
  (`feature/*`, `release/*`, `hotfix/*`), tags, and stash entries.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of the Unit 3 topics previewed in Unit 2 (`GitHub Flow vs.
  Git Flow`, `git stash`, `git rebase`, `git cherry-pick`) plus `release`/`hotfix`
  tagging and Trunk-Based Development comparison are covered in progressive
  step-by-step order.
- **SC-002**: A beginner who completed Units 1 and 2 (with no prior CS
  background) can follow every hands-on step from strategy selection through
  Git Flow, `stash`, `rebase`, and `cherry-pick` without unexplained jargon.
- **SC-003**: Automated Markdown GFM validation reports 0 rendering errors
  (0 broken list code fences, 0 `*{3,}` occurrences, and 0 broken
  `punctuation + ** + particle` bold sequences).
- **SC-004**: 100% of the CLI Git branching, tagging, stash, rebase,
  cherry-pick, and abort/recovery command sequences in the guide pass real Git
  execution verification.

## Assumptions

- Learners have already completed Unit 1 (`docs/git-practice-guide.md`) and
  Unit 2 (`docs/github-practice-guide.md`) and have Git (`2.23` or newer) and
  a POSIX-compatible shell available.
- Trunk-Based Development is covered conceptually (with its CI/CD and feature-flag
  prerequisites) rather than requiring learners to set up external CI/CD
  pipelines.
- All Unit 3 hands-on exercises run in a standalone local practice repository
  (requiring no live GitHub network connection), while noting how remote
  commands such as `git push origin <tag>` and `--force-with-lease` apply in
  team repositories.
- Exact deliverable file path and verification test structure will be
  finalized during `/speckit-plan`.
