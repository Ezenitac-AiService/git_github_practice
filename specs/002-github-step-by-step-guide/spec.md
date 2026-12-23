# Feature Specification: Step-by-Step GitHub & Collaboration Practice Guide

**Feature Branch**: `002-github-step-by-step-guide`

**Created**: 2026-12-08

**Status**: Draft

**Input**: User description: "/home/silverwoods/DEV/CODE/python/23_github 폴더의 다음 큰 대단원 단계로 github 교안이 있어, git 교안을 작성한것과 같은 단계로 현재 작업 폴더에 github 실습 교안을 작성하는 스펙"

## Clarifications

### Session 2026-12-08

- Q: Should the `23_github` remote and collaboration topics be broken down into finer-grained single-concept steps with a dedicated GitHub HTTPS authentication step (GCM/PAT) before the first `push`? → A: Yes, decompose into fine-grained single-concept sequential steps (17 steps) and add a dedicated GitHub authentication prep step (GCM browser login and PAT) before the first `push`.
- Q: How should merge conflicts (`<<<<<<<`, `=======`, `>>>>>>>`) and GitHub panic situations (`push` rejection, accidental commits on `main`, authentication/remote URL errors) be structured? → A: Include a dedicated Panic Escape & Troubleshooting Guide at the end of the document covering all 4 crisis scenarios.
- Q: How does Unit 2 (`002-github-step-by-step-guide`) position itself relative to Unit 3 (Branching Strategies)? → A: Unit 2 focuses on GitHub remote workflows and basic branch/PR collaboration, while formal branching strategies (Git Flow, `stash`, `rebase`, `cherry-pick`) are scoped to Unit 3 and briefly previewed at the end of Unit 2.
- Q: How should Part 3 (Collaborators & Pull Request review) handle solo self-study learners vs. paired trainees? → A: Document both paths explicitly—paired trainees invite a partner and cross-review, while solo learners skip collaborator invitation and complete branch push, PR creation, self-review, and merge on their own repository.
- Q: Should Part 1 explicitly guard against the GitHub "Add a README file" initial-push trap, nested `.git` directories during `git clone`, and broken `.png` image references? → A: Yes—require an empty GitHub repository warning, require leaving any existing `.git` folder (`cd ..`) before `git clone`, and use text-based GitHub UI instructions instead of `.png` image links.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Connect Local Git Repositories to GitHub and Sync Changes (Priority: P1)

A non-CS vocational trainee (high school graduate or higher) who has completed
the local Git basics guide follows the GitHub remote-connection section
(derived from `23_github/github.md`) to connect an existing or newly created
local Git repository to a GitHub remote repository, rename the default branch to
`main`, push commits, clone an existing repository, pull remote updates before
editing, and inspect or update remote connections.

**Why this priority**: Connecting local Git work to a remote GitHub repository
(`remote`, `push`, `pull`, `clone`) is the foundational prerequisite for backing
up code and participating in any team workflow.

**Independent Test**: Can be fully tested by having a beginner follow the remote
setup, clone, pull-before-push, and remote management steps against a remote
repository and confirm that commits synchronize cleanly in both directions.

**Acceptance Scenarios**:

1. **Given** an existing local Git repository and a newly created empty remote
   repository, **When** the learner adds `origin`, sets the branch to `main`,
   and pushes with `-u`, **Then** the local commits appear on the remote
   repository.
2. **Given** a brand-new local directory and a newly created empty remote
   repository, **When** the learner creates `README.md`, initializes Git,
   commits, sets `main`, adds `origin`, and pushes, **Then** both repositories
   share the initial commit.
3. **Given** an existing remote repository URL, **When** the learner runs
   `git clone`, **Then** a new local folder with the repository's files and
   history is created.
4. **Given** a connected repository, **When** the learner pulls remote changes
   before editing, commits local edits, and pushes, **Then** remote and local
   histories stay synchronized; and when inspecting or changing remotes
   (`remote -v`, `remote remove`, `remote add`), the configured remote URL
   updates as expected.

---

### User Story 2 - Collaborate Safely with Branches and Pull Requests (Priority: P2)

A trainee follows the collaboration workflow section (derived from
`23_github/협업.md`) to invite or join collaborators, protect `main` by
creating and switching to a feature branch, push that branch to GitHub, open a
Pull Request (PR) for code review and merge into `main`, and finally synchronize
their local `main` branch and clean up the merged feature branch.

**Why this priority**: Real-world team projects require branch isolation and Pull
Request reviews rather than pushing directly to `main`; learning the complete
loop prevents accidental overwrites of shared team code.

**Independent Test**: Can be tested independently by creating a feature branch
from `main`, committing and pushing changes on that branch, merging into `main`,
and verifying that switching back to `main`, pulling, and deleting the merged
branch leaves a clean, up-to-date local repository.

**Acceptance Scenarios**:

1. **Given** a cloned repository with `main` checked out, **When** the learner
   creates and switches to a new feature branch, **Then** `git branch` confirms
   the active branch is no longer `main`.
2. **Given** commits made on a feature branch, **When** the learner pushes the
   branch (`git push -u origin <branch>`), **Then** the branch is available on
   GitHub for opening a Pull Request and line-by-line code review.
3. **Given** a Pull Request has been merged into `main` on GitHub, **When** the
   learner switches back to local `main`, pulls `origin main`, and deletes the
   local feature branch, **Then** local `main` reflects the merged changes and
   the temporary branch is removed.

---

### User Story 3 - Handle GitHub Authentication, Conflicts, and Beginner Pitfalls (Priority: P3)

A trainee encounters common real-world GitHub friction points—such as
authentication failures, `push` rejections due to unpulled remote commits,
merge conflicts after `pull`, or accidentally committing directly on `main`—and
uses clear inline guidance and troubleshooting steps in the guide to recover
safely without losing work.

**Why this priority**: Remote GitHub workflows introduce network, permission,
and multi-author conflict errors that easily cause beginner panic if not
anticipated and explained in plain language.

**Independent Test**: Can be tested independently by simulating a non-fast-forward
push rejection or merge conflict and verifying that following the guide's
resolution steps restores a clean, synchronized repository state.

**Acceptance Scenarios**:

1. **Given** a remote repository with newer commits not yet in the local
   repository, **When** the learner attempts to push and gets rejected, **Then**
   the guide explains why the rejection occurred and walks through pulling,
   resolving any conflict markers, committing, and pushing again.
2. **Given** a beginner encountering HTTPS authentication prompts or remote URL
   typos, **When** they consult the guide's troubleshooting section, **Then**
   they find plain-Korean steps to verify credentials/tokens and fix the remote
   URL with `git remote -v` / `git remote remove` / `git remote add`.

---

### Edge Cases

- What happens when a learner checks "Add a README file" or `.gitignore` while
  creating a new GitHub repository and then attempts an initial `git push`?
  The guide MUST warn learners upfront to create an empty repository (leaving
  those checkboxes unchecked) so the initial push does not fail with
  `unrelated histories`.
- What happens when a learner runs `git clone` while still inside an existing
  local Git repository (`git-practice` or `ex02`)? The guide MUST instruct
  learners to move back to a parent folder (`cd ..`) first so `.git`
  repositories are never nested.
- What happens when `23_github/github.md` or `23_github/협업.md` uses
  placeholder URLs (e.g., `https://github.com/계정이름/저장소이름.git`) or
  instructor-specific URLs (e.g., `https://github.com/Ezenitac-AiService`)?
  The guide MUST clearly indicate which parts learners replace with their own
  GitHub username and repository name so no learner copies an inaccessible URL
  literally.
- What happens when a learner runs `git push` without running `git pull` first
  and encounters a `rejected (fetch first)` error? The guide MUST explain in
  plain Korean why `pull` is required before `push` and how to resolve a merge
  conflict if one occurs.
- What happens when a learner forgets to switch off `main` before starting
  feature work? The guide MUST explain how to check the current branch before
  editing and how to recover safely without pushing directly to `main`.
- What happens when a learner encounters GitHub/branching jargon (`remote`,
  `origin`, `clone`, `pull`, `push`, `branch`, `switch`, `Pull Request`,
  `merge`, `conflict`, `code review`)? Each term MUST be explained inline in
  plain Korean on first use without assuming CS theory.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The deliverable MUST be a single consolidated Korean
  learner-facing Markdown guide covering all remote repository and
  collaboration topics from `23_github/github.md` and `23_github/협업.md`,
  decomposed into fine-grained single-concept sequential steps (17 steps)
  matching the progressive style of `docs/git-practice-guide.md`.
- **FR-002**: Each step MUST include a clear learning objective, runnable
  commands (and GitHub web UI steps where applicable, such as creating a repo,
  inviting collaborators, opening a Pull Request, and adding code review
  comments), expected observations, and a verification checkpoint.
- **FR-003**: Unavoidable technical terms (`remote`, `origin`, `clone`,
  `pull`, `push`, `branch`, `switch`, `Pull Request`, `merge`, `conflict`,
  `code review`) MUST be explained inline in plain, non-CS-major-friendly Korean
  on first appearance.
- **FR-004**: The remote setup steps (derived from `23_github/github.md`) MUST
  include a dedicated GitHub HTTPS authentication preparation step (covering
  Git Credential Manager browser login and Personal Access Token usage, with a
  security warning never to embed tokens in remote URLs) before the first
  `push`. They MUST warn learners to create an **empty** GitHub repository
  (without checking "Add a README file" or `.gitignore`) for initial push labs,
  cover both connecting an existing local repository and initializing a
  brand-new local + GitHub repository, and instruct learners to exit any
  existing `.git` directory (`cd ..`) before running `git clone` (using
  text-based UI instructions rather than `.png` image links).
- **FR-005**: The synchronization and remote-management steps MUST enforce the
  `pull` → edit → `add` → `commit` → `push` habit, explain why `pull` precedes
  `push`, and cover inspecting, removing, and re-adding remotes
  (`git remote -v`, `git remote remove`, `git remote add`), including the
  convention behind naming the primary remote `origin`.
- **FR-006**: The collaboration steps (derived from `23_github/협업.md`) MUST
  cover inviting/accepting GitHub collaborators (explicitly noting that solo
  learners skip the invite step and complete the PR/self-review/merge loop on
  their own repository), creating and switching to a feature branch
  (`git branch`, `git switch`, optionally noting the `git switch -c` shortcut),
  pushing the feature branch, creating and reviewing a Pull Request on GitHub,
  and post-merge local cleanup (`git switch main`, `git pull origin main`,
  `git branch -d`).
- **FR-007**: The guide MUST include clear placeholder guidance so learners
  substitute their own GitHub account name, repository name, and branch name
  rather than copying example placeholders literally.
- **FR-008**: The Markdown document MUST comply with GitHub Flavored Markdown
  (GFM / CommonMark) rendering rules defined in Constitution Principle V:
  proper indentation for fenced code blocks inside lists, no `*{3,}` or nested
  emphasis, and `<strong>...</strong>` (or rephrasing) whenever closing bold
  markers follow punctuation and precede a Korean particle or word character.
- **FR-009**: All Git commands, flags, and behaviors in the guide MUST reflect
  authentic, verified Git and GitHub workflows (Constitution Principles II and
  III).
- **FR-010**: The guide MUST include a dedicated Panic Escape & Troubleshooting
  section covering: (a) resolving non-fast-forward `push` rejections
  (`rejected (fetch first)` via `git pull`), (b) resolving merge conflict
  markers (`<<<<<<<`, `=======`, `>>>>>>>`) step by step, (c) safely moving
  accidental commits made on `main` to a new feature branch without losing
  work, and (d) fixing GitHub HTTPS authentication failures or remote URL
  typos (`git remote -v` / `git remote remove` / `git remote add`).
- **FR-011**: The guide MUST conclude with a brief conceptual Next-Unit Preview
  table introducing **Unit 3: Branching Strategies** (e.g., GitHub Flow vs.
  Git Flow, `git stash`, `git rebase`, `git cherry-pick`) without requiring
  hands-on execution in Unit 2.

### Key Entities

- **GitHub Practice Step**: A numbered unit in the guide covering either a
  terminal Git remote/branch operation or a GitHub web UI action, containing an
  objective, plain-Korean explanation, commands or UI steps, expected
  observation, and checkpoint.
- **Local-Remote Repository Pair**: The trainee's local Git working repository
  and its paired remote GitHub repository (`origin`), synchronized via `clone`,
  `pull`, and `push` across `main` and feature branches.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of the remote and collaboration topics from
  `23_github/github.md` and `23_github/협업.md` are covered in progressive
  step-by-step order with complete, error-free commands and UI instructions.
- **SC-002**: A beginner who completed the local Git basics guide (and has no
  prior CS background) can follow the guide from creating/connecting a remote
  repository through completing a branch-based Pull Request cycle without
  unexplained jargon.
- **SC-003**: Automated Markdown GFM validation reports 0 rendering errors
  (0 broken list code fences, 0 `*{3,}` occurrences, and 0 broken
  `punctuation + ** + particle` bold sequences).
- **SC-004**: 100% of the CLI Git remote, branch, clone, pull, push, merge, and
  cleanup command sequences in the guide pass real Git execution verification.

## Assumptions

- Learners have already completed the local Git basics curriculum
  (`docs/git-practice-guide.md`) and have Git (`2.23` or newer, supporting
  `git switch` and `git restore`), a POSIX-compatible shell (Git Bash on
  Windows, or Terminal on macOS/Linux), and a GitHub account.
- The guide builds directly on the conventions established in
  `docs/git-practice-guide.md` (Unit 1: Local Git Basics) and covers Unit 2
  (GitHub Remote & Basic Branch/PR Collaboration). Advanced branching strategies
  (such as Git Flow vs. GitHub Flow policies, `stash`, `rebase`, and
  `cherry-pick`) are deferred to Unit 3 (브랜치 전략) and only previewed
  conceptually at the end of this guide. Exact file paths and verification
  details will be finalized during `/speckit-plan`.
