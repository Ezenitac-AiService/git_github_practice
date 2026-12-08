# Data Model: Step-by-Step GitHub & Collaboration Practice Guide

**Feature**: `002-github-step-by-step-guide` | **Date**: 2026-12-08

## Entities

### 1. GitHubPracticeGuide (`docs/github-practice-guide.md`)

- **Purpose**: Single consolidated Korean Markdown guide for Unit 2 (GitHub Remote & Basic Branch/PR Collaboration).
- **Required Sections**:
  1. **Title & Introduction**: Unit 2 positioning (building on Unit 1 `docs/git-practice-guide.md`), prerequisites (Git 2.23+, POSIX shell, GitHub account).
  2. **Practice Steps (`1` through `17`)**: Ordered progressive units across 3 parts (Remote Setup & Clone, Daily Sync, Collaboration & PR).
  3. **Panic Escape & Troubleshooting Guide**: 4 crisis scenarios (`rejected (fetch first)`, `<<<<<<<`/`=======`/`>>>>>>>` merge conflict resolution, accidental commit on `main` recovery, HTTPS auth / remote URL fix).
  4. **Next-Unit Preview Table (Unit 3: Branching Strategies)**: Brief conceptual table (`GitHub Flow vs. Git Flow`, `git stash`, `git rebase`, `git cherry-pick`) without hands-on labs.

### 2. GitHubPracticeStep (17 instances inside `GitHubPracticeGuide`)

- **Fields**:
  - `step_number`: Integer `1..17` (strictly sequential)
  - `title`: Korean descriptive title
  - `objective`: Plain-Korean explanation of why the step is needed
  - `inline_glossary` (optional): Plain-Korean definitions of newly introduced terms (`remote`, `origin`, `clone`, `pull`, `push`, `branch`, `switch`, `Pull Request`, `merge`, `conflict`, `code review`, `PAT`, `GCM`)
  - `commands_or_ui`: Runnable POSIX/Git commands and/or text-based GitHub Web UI steps (no `*.png` image links)
  - `expected_observation`: Expected terminal or web UI state
  - `checkpoint`: Self-check confirmation before advancing
- **Validation Rules**:
  - Step 1 MUST explain HTTPS auth (GCM/PAT) and warn never to embed tokens in remote URLs.
  - Step 2 MUST warn learners to create an empty repository (without checking `Add a README file` or `.gitignore`).
  - Step 5 MUST instruct learners to exit any existing `.git` directory (`cd ..`) before running `git clone`.
  - Step 10 MUST document both solo self-study and paired collaborator paths.

### 3. LocalRemoteRepoPair (Runtime state in E2E tests)

- **Components**:
  - `bare_origin`: Local bare Git repository (`git init --bare`) simulating GitHub `origin`
  - `local_author_a`: Trainee's primary local repository (`git-practice` / `ex02` / cloned repo)
  - `local_author_b` (for sync/conflict/PR simulation): Second local clone simulating a teammate or GitHub PR merge on `origin`
- **State Transitions**:
  1. `Local Only` → `Connected & Pushed` (`remote add origin` + `branch -M main` + `push -u origin main`)
  2. `Remote Only` → `Cloned` (`git clone` in non-nested directory)
  3. `Behind Remote` → `Rejected Push` → `Pulled & Synced` (or `Conflicted` → `Resolved` → `Committed` → `Pushed`)
  4. `On main` → `Feature Branch` (`git branch` + `git switch`) → `Branch Pushed` → `Merged on Remote` → `Local main Pulled & Branch Deleted` (`git branch -d`)
