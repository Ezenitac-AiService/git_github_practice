# Feature Specification: Step-by-Step Git Practice Guide

**Feature Branch**: `001-git-step-by-step-guide`

**Created**: 2026-12-07

**Status**: Draft

**Input**: User description: "/home/silverwoods/DEV/CODE/python/22_git/git.txt 파일의 내용을 각 단계별로 실습하는 마크다운 문서를 작성하기 위한 스펙"

## Clarifications

### Session 2026-12-07

- Q: Should the 14-step Git practice guide be authored as a single consolidated Markdown document or split across multiple topic-based files? → A: Single consolidated Markdown document.
- Q: Which terminal environment should file creation and editing commands in Steps 3, 7, and 12 target? → A: Unified POSIX shell commands (compatible with Windows Git Bash, macOS Terminal, and Linux Bash).
- Q: How should Step 1 (`git config --global`) handle shared classroom PCs or machines with existing Git user configuration? → A: Keep `--global` per `git.txt`, but instruct learners to check existing configuration first and include a `--local` alternative note for shared PCs.
- Q: Should essential beginner steps from Pro Git Chapter 2 (dedicated practice folder creation, `git diff`, and `git commit --amend`) be added to the guide, and how should steps be numbered? → A: Integrate them into the main flow and renumber the curriculum sequentially (17 steps total, preserving all 14 `git.txt` topics).
- Q: How should beginner panic situations (Vim trap, `reset --hard` recovery via `reflog`, `detached HEAD`, `.gitignore` on already-tracked files) and advanced Git commands (`branch`/`switch`/`merge`, `stash`, `rebase`, `remote`) be handled? → A: Include a dedicated Panic Escape & Troubleshooting Guide plus a conceptual Next-Steps Preview table (without hands-on labs for advanced commands).

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Complete Core Local Git Workflow Step by Step (Priority: P1)

A non-CS vocational trainee (high school graduate or higher) opens the Korean
step-by-step Markdown guide and follows Steps 1 through 8 of `git.txt` in order:
configuring Git user identity, initializing a local repository, creating a file,
inspecting repository status, staging the file, creating an initial commit,
modifying and committing the file again, and reviewing commit history.

**Why this priority**: Steps 1–8 form the foundational daily Git workflow. Without
completing these steps successfully, learners cannot practice undoing changes or
ignoring files in later steps.

**Independent Test**: Can be fully tested by having a beginner with no prior Git
knowledge follow Steps 1–8 from the guide in a fresh directory and verify that
each step produces the described repository state and commit history.

**Acceptance Scenarios**:

1. **Given** a fresh local environment with Git installed and no prior repository,
   **When** the learner follows Steps 1–2, **Then** they configure their user
   name and email, verify both values, and initialize a new repository with a
   `.git` directory.
2. **Given** an initialized repository, **When** the learner follows Steps 3–6,
   **Then** they create `01.txt`, observe it as untracked, stage it, observe it
   as staged, and record the first commit (`"파일추가 : 01.txt"`).
3. **Given** a repository with at least one commit, **When** the learner follows
   Steps 7–8, **Then** they append content to `01.txt`, commit the update
   (`"수정 : 01.txt"`), verify a clean status, and view both full and one-line
   commit logs.

---

### User Story 2 - Safely Undo Staging, Edits, and Commits (Priority: P2)

A trainee who has completed at least two commits follows Steps 9 through 11 of
`git.txt` to roll back to an earlier commit (`--soft` vs. `--hard`), unstage a
staged file, and discard working-directory modifications to a tracked file.

**Why this priority**: Beginners frequently make mistakes after committing or
staging files; understanding safe vs. irreversible undo operations prevents data
loss and builds confidence.

**Independent Test**: Can be tested independently on a repository with two or
more commits by executing the documented undo exercises and confirming the
expected working tree, staging area, and commit history states—including clear
warnings before destructive operations.

**Acceptance Scenarios**:

1. **Given** a repository with at least two commits, **When** the learner
   follows Step 9 for `--soft`, **Then** the commit pointer moves back while
   preserving changes in the staging area, and the guide explains why `checkout`
   was split in Git 2.23+.
2. **Given** a repository with multiple commits, **When** the learner reads Step
   9 for `--hard`, **Then** the guide displays an explicit, unmistakable warning
   that subsequent work is permanently deleted and unrecoverable before showing
   the command.
3. **Given** a file that is staged or modified in the working directory,
   **When** the learner follows Steps 10–11, **Then** they successfully unstage
   the file with `restore --staged` and discard working-tree edits with
   `restore`.

---

### User Story 3 - Exclude Untracked Files with `.gitignore` (Priority: P3)

A trainee follows Steps 12 through 14 of `git.txt` to create a `.gitignore`
file, list file and folder patterns to exclude from version control, verify that
matching files do not appear when staging, and learn how to generate templates
using `gitignore.io`.

**Why this priority**: Managing ignored files is essential for real-world
projects (avoiding secrets, temporary files, and build outputs) and completes
the 14-step `git.txt` curriculum.

**Independent Test**: Can be tested independently by creating a `.gitignore`
file and matching sample files/folders in a repository, then confirming they are
excluded from `git status` and `git add`.

**Acceptance Scenarios**:

1. **Given** a Git repository with untracked temporary files or folders,
   **When** the learner follows Steps 12–13, **Then** they create `.gitignore`,
   add the target file and folder names, and verify that those entries are not
   picked up by staging.
2. **Given** a learner needing ignore rules for a specific language or tool,
   **When** they follow Step 14, **Then** they understand how to visit
   `https://www.gitignore.io/` and generate a `.gitignore` template.

---

### Edge Cases

- What happens when `git.txt` contains a typo (such as `git statu` in Step 7)?
  The guide MUST present the correct command (`git status`) and MAY briefly note
  the typo so learners are not confused if they compare against `git.txt`.
- What happens when a learner runs Step 9 (`git reset --hard`) without noticing
  the risk? The guide MUST highlight the irreversible data-loss warning for
  uncommitted changes before the command block, recommend practicing on a
  disposable commit, and explain in the troubleshooting section that already
  committed history may still be recoverable via `git reflog`.
- What happens when a learner runs `git commit` without `-m` and gets trapped
  in the default Vim editor? The troubleshooting guide MUST provide exact
  step-by-step escape keys (`Esc`, `:q!`, `Enter`).
- What happens when a learner tries Step 9 without a valid commit hash? The
  guide MUST explain in plain Korean how to copy a real commit hash from
  `git log --oneline` rather than typing the literal placeholder text.
- What happens when a learner encounters technical terms (`repository`,
  `staging area`, `commit`, `hash`, `untracked`, `HEAD` / `reset`)? Each term
  MUST be explained inline in plain Korean on first use without assuming CS
  theory.
- What happens when a learner runs Step 1 (`git config --global`) on a shared
  classroom PC or a machine with existing Git identity settings? The guide MUST
  instruct learners to check current settings first and note that `--local` can
  be used after `git init` (Step 2) to avoid overwriting global settings.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The deliverable MUST be a single consolidated Korean
  learner-facing Markdown document that covers all 14 topics from `git.txt`
  plus 3 essential Pro Git Chapter 2 beginner steps (creating a dedicated
  practice directory before `git init`, inspecting line changes with
  `git diff`, and amending the latest commit with `git commit --amend`),
  renumbered sequentially as a 17-step progressive curriculum.
- **FR-002**: Each step MUST include a clear learning objective, the exact
  command(s) to run, what the learner should observe in the output, and a brief
  checkpoint to confirm success before moving to the next step.
- **FR-003**: Unavoidable technical terms (e.g., repository, `.git`, staging,
  commit, commit hash, `.gitignore`) MUST be explained inline in plain,
  non-CS-major-friendly Korean on first appearance.
- **FR-004**: The file-modification step (corresponding to `git.txt` Step 7)
  MUST correct the `git statu` typo to `git status` so every command in the
  guide executes cleanly without error.
- **FR-005**: The `git reset` step (corresponding to `git.txt` Step 9) MUST
  clearly contrast `--soft` and `--hard`, explain how to obtain a real commit
  hash from `git log --oneline`, and place a prominent data-loss warning before
  `--hard`.
- **FR-006**: The `.gitignore` steps (corresponding to `git.txt` Steps 12–14)
  MUST guide the learner through creating `.gitignore`, verifying that ignored
  files/folders are excluded from `git add`, and using
  `https://www.gitignore.io/` to generate templates.
- **FR-007**: The Markdown document MUST comply with GitHub Flavored Markdown
  (GFM / CommonMark) rendering rules defined in Constitution Principle V:
  proper indentation for fenced code blocks inside lists, no `*{3,}` or nested
  emphasis, and `<strong>...</strong>` (or rephrasing) whenever closing bold
  markers follow punctuation and precede a Korean particle or word character.
- **FR-008**: All commands, expected behaviors, and explanations in the guide
  MUST reflect authentic, verified Git behavior (Constitution Principles II and
  III) rather than guesswork.
- **FR-009**: File creation and editing steps (Steps 3, 7, and 12) MUST use
  unified POSIX shell commands compatible with Windows Git Bash, macOS
  Terminal, and Linux Bash.
- **FR-010**: Step 1 MUST follow `git.txt` by teaching `git config --global`
  for `user.name` and `user.email`, while instructing learners to inspect
  existing settings first and noting `--local` (available after Step 2
  `git init`) for shared PCs.
- **FR-011**: The guide MUST include a dedicated Panic Escape & Troubleshooting
  section covering: (a) escaping Vim after running `git commit` without `-m`,
  (b) recovering committed history after `git reset --hard` via `git reflog`
  (clarifying that uncommitted edits cannot be recovered), (c) returning safely
  from a `detached HEAD` state, and (d) untrack-after-`.gitignore` using
  `git rm --cached`.
- **FR-012**: The guide MUST include a brief conceptual Next-Steps Preview
  table introducing advanced/collaborative commands (`branch`/`switch`/`merge`,
  `stash`, `rebase`, `cherry-pick`, `remote`/`push`/`pull`) with one-line
  plain-Korean descriptions, without requiring hands-on execution.

### Key Entities

- **Practice Step (1–17)**: A single numbered unit in the guide corresponding to
  one item in the 17-step curriculum (`git.txt` Steps 1–14 plus 3 Pro Git
  Chapter 2 additions), containing a title, plain-language explanation,
  runnable commands, expected observation, and verification checkpoint.
- **Practice Workspace**: The temporary local directory and sample files (such as
  `01.txt` and `.gitignore`) that the learner creates and modifies while
  following Steps 1–17.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of the 14 topics in `git.txt` and the 3 Pro Git Chapter 2
  additions are represented in progressive order (17 steps total) with
  complete, executable commands and zero command typos.
- **SC-002**: A beginner with no prior CS background can follow Steps 1–17 from
  start to finish in a fresh local directory without encountering undocumented
  prerequisites or unexplained jargon.
- **SC-003**: Automated Markdown GFM validation reports 0 rendering errors
  (0 broken list code fences, 0 `*{3,}` occurrences, and 0 broken
  `punctuation + ** + particle` bold sequences).
- **SC-004**: 100% of the practice commands and expected state transitions
  described in the guide pass real execution verification in a clean local
  environment.

## Assumptions

- Learners have Git (version 2.23 or newer, supporting `git restore`) and a
  POSIX-compatible shell (Git Bash on Windows, or default Terminal on
  macOS/Linux) available on their machine.
- The guide focuses hands-on labs on local Git operations and `.gitignore`
  across the 17 sequential steps; remote GitHub workflows (`remote`, `push`,
  `pull`, `clone`) and branching/rebasing are only previewed conceptually in
  the Next-Steps Preview table.
- The deliverable is a single consolidated Korean Markdown guide in the
  repository (exact file path and any supporting verification scripts will be
  finalized during `/speckit-plan`).
