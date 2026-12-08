---

description: "Task list for implementing and verifying the 17-step Korean GitHub & Collaboration practice guide"
---

# Tasks: Step-by-Step GitHub & Collaboration Practice Guide

**Input**: Design documents from `/specs/002-github-step-by-step-guide/`
**Prerequisites**: `plan.md` (required), `spec.md` (required), `research.md`, `data-model.md`, `quickstart.md`

**Tests**: Automated `unittest` suites (`tests/test_markdown_gfm.py`, `tests/test_github_guide_structure.py`, `tests/test_github_steps_e2e.py`) are included per Constitution Principles III, IV, and V (written Red-first before implementing guide sections).

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., `US1`, `US2`, `US3`)
- Include exact file paths and `data-model.md` citations where constrained fields apply

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Initialize the Unit 2 consolidated guide skeleton

- [X] T001 Create initial Unit 2 Korean guide header, Unit 1 prerequisite link, and Git 2.23+/POSIX/GitHub account prerequisites in `docs/github-practice-guide.md` (citing `GitHubPracticeGuide` in `data-model.md`)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Extend shared GFM lint and establish Unit 2 structural validation before authoring story content

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T002 [P] Update GFM lint test to validate all `docs/*.md` guides (reusing `find_gfm_violations`) in `tests/test_markdown_gfm.py`
- [X] T003 [P] Write base Unit 2 structure test harness (checking `GitHubPracticeGuide.Required Sections`, sequential `GitHubPracticeStep.step_number` `1..17` in `data-model.md`, and zero `*.png` image links) in `tests/test_github_guide_structure.py`

**Checkpoint**: Foundation ready — user story implementation can now begin

---

## Phase 3: User Story 1 - Connect Local Git Repositories to GitHub and Sync Changes (Priority: P1) 🎯 MVP

**Goal**: Deliver Steps 1–9 in `docs/github-practice-guide.md` covering HTTPS auth prep, empty repo creation, connecting existing & new repos, cloning safely, remote inspection/replacement, and `pull`-before-`push` sync

**Independent Test**: Run `tests/test_github_guide_structure.py` (US1 checks) and `tests/test_github_steps_e2e.py` (Steps 1–9 against real local `git init --bare` remotes)

### Tests for User Story 1 (Red-First)

- [X] T004 [P] [US1] Add US1 structural assertions for Steps 1–9 (GCM/PAT auth & no-token-in-URL warning, empty-repo warning, `cd ..` before `git clone`, `remote -v`/`remove`/`add`, `pull` before `push`) in `tests/test_github_guide_structure.py`
- [X] T005 [P] [US1] Write real `git` bare-remote E2E tests for Steps 1–9 (`LocalRemoteRepoPair` in `data-model.md`) with isolated `GIT_CONFIG_GLOBAL` in `tests/test_github_steps_e2e.py`

### Implementation for User Story 1

- [X] T006 [US1] Author Steps 1–5 (HTTPS GCM/PAT auth prep, empty GitHub repo creation, connecting `git-practice`, initializing `ex02`, and `cd ..` + `git clone` with text-only UI instructions) including `GitHubPracticeStep.title`, `objective`, `inline_glossary`, `commands_or_ui`, `expected_observation`, and `checkpoint` (`data-model.md`) in `docs/github-practice-guide.md`
- [X] T007 [US1] Author Steps 6–9 (`git remote -v`/`remove`/`add` & `origin` convention, `git pull origin main`, edit+`add`+`commit`+`push`, and `rejected (fetch first)` explanation) in `docs/github-practice-guide.md`

**Checkpoint**: User Story 1 (Steps 1–9) is complete and passes GFM, structure, and bare-remote E2E tests independently

---

## Phase 4: User Story 2 - Collaborate Safely with Branches and Pull Requests (Priority: P2)

**Goal**: Deliver Steps 10–17 in `docs/github-practice-guide.md` covering collaborator setup (solo & paired paths), feature branching, branch push, Pull Request creation, `+` code review, merge, local `main` pull, and branch cleanup

**Independent Test**: Run `tests/test_github_guide_structure.py` (US2 checks) and `tests/test_github_steps_e2e.py` (Steps 10–17 feature branch → PR merge simulation → `main` pull & `branch -d`)

### Tests for User Story 2 (Red-First)

- [X] T008 [P] [US2] Add US2 structural assertions for Steps 10–17 (solo vs. paired collaborator guidance, `git branch`, `git switch` + `-c` shortcut, PR & `+` code review, `git switch main`, `git pull origin main`, `git branch -d`) in `tests/test_github_guide_structure.py`
- [X] T009 [P] [US2] Add real `git` bare-remote E2E tests for Steps 10–17 (`LocalRemoteRepoPair` branch/merge/cleanup transitions in `data-model.md`) in `tests/test_github_steps_e2e.py`

### Implementation for User Story 2

- [X] T010 [US2] Author Steps 10–13 (Collaborators solo/paired guidance, `main` protection & `git branch`, `git switch` + `-c` shortcut, feature-branch commit & `push -u origin <branch>`) in `docs/github-practice-guide.md`
- [X] T011 [US2] Author Steps 14–17 (GitHub PR creation, `+` line code review & merge, `git switch main` + `git pull origin main`, and `git branch -d`) in `docs/github-practice-guide.md`

**Checkpoint**: User Stories 1 and 2 both work and pass automated verification independently

---

## Phase 5: User Story 3 - Handle GitHub Authentication, Conflicts, and Beginner Pitfalls + Unit 3 Preview (Priority: P3)

**Goal**: Deliver the 4-scenario Panic Escape & Troubleshooting Guide and the conceptual Unit 3 (Branching Strategies) preview table in `docs/github-practice-guide.md`

**Independent Test**: Run `tests/test_github_guide_structure.py` (US3 checks) and `tests/test_github_steps_e2e.py` (`push` rejection → real `<<<<<<<` conflict resolution & `main` commit rescue)

### Tests for User Story 3 (Red-First)

- [X] T012 [P] [US3] Add US3 structural assertions for the 4 Panic Escape scenarios (`rejected (fetch first)`, `<<<<<<<`/`=======`/`>>>>>>>`, accidental `main` commit, auth/URL fix) and Unit 3 preview table (`GitHubPracticeGuide` in `data-model.md`) in `tests/test_github_guide_structure.py`
- [X] T013 [P] [US3] Add real `git` bare-remote E2E tests for US3 (non-fast-forward `push` rejection, real merge conflict marker resolution, and rescuing an accidental commit on `main`) in `tests/test_github_steps_e2e.py`

### Implementation for User Story 3

- [X] T014 [US3] Author the 4-scenario Panic Escape & Troubleshooting Guide in `docs/github-practice-guide.md`
- [X] T015 [US3] Author the conceptual Next-Unit Preview table for Unit 3: Branching Strategies (`GitHub Flow vs. Git Flow`, `git stash`, `git rebase`, `git cherry-pick`) in `docs/github-practice-guide.md`

**Checkpoint**: All 3 user stories (17 steps + Panic Escape Guide + Unit 3 Preview) are complete

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final pedagogical clarity review, placeholder consistency check, and full repository validation

- [X] T016 Review `docs/github-practice-guide.md` for non-CS beginner readability, clear placeholder substitution instructions, inline Korean glossary completeness, and zero broken image links (Constitution Principle I)
- [X] T017 Run full `quickstart.md` validation (`python3 -m unittest discover -s tests -v`) and confirm all Unit 1 and Unit 2 GFM, structure, and real `git` E2E tests pass

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies — start immediately
- **Foundational (Phase 2)**: Depends on Setup — BLOCKS all user stories
- **User Stories (Phase 3 → Phase 4 → Phase 5)**: Depend on Foundational phase; because all three stories edit `docs/github-practice-guide.md`, execute sequentially in priority order (`US1` → `US2` → `US3`)
- **Polish (Phase 6)**: Depends on Phases 3–5 completion

### Within Each User Story

- Test tasks (`T004`/`T005`, `T008`/`T009`, `T012`/`T013`) MUST be written and confirmed failing (Red) before authoring the corresponding sections in `docs/github-practice-guide.md` (Green)
- Parallel `[P]` test tasks target distinct test files (`tests/test_github_guide_structure.py` vs. `tests/test_github_steps_e2e.py`)

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1 (Setup) and Phase 2 (Foundational shared GFM + Unit 2 structure tests)
2. Complete Phase 3 (US1: Steps 1–9)
3. **STOP and VALIDATE**: Run `python3 -m unittest discover -s tests -v`

### Incremental Delivery

1. Setup + Foundational → Validation harness ready
2. Add User Story 1 (Steps 1–9) → Validate independently (MVP)
3. Add User Story 2 (Steps 10–17) → Validate independently
4. Add User Story 3 (Panic Escape Guide + Unit 3 Preview) → Validate independently
5. Polish & final full-suite run (`T016`–`T017`)
