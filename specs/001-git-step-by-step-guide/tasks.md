---

description: "Task list for implementing and verifying the 17-step Korean Git practice guide"
---

# Tasks: Step-by-Step Git Practice Guide

**Input**: Design documents from `/specs/001-git-step-by-step-guide/`
**Prerequisites**: `plan.md` (required), `spec.md` (required), `research.md`, `data-model.md`, `quickstart.md`

**Tests**: Automated `unittest` suites (`tests/test_markdown_gfm.py`, `tests/test_guide_structure.py`, `tests/test_git_steps_e2e.py`) are included per Constitution Principles III, IV, and V (written Red-first before implementing guide sections).

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., `US1`, `US2`, `US3`)
- Include exact file paths and `data-model.md` citations where constrained fields apply

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Initialize directory layout and create the consolidated guide skeleton

- [X] T001 Create `docs/` and `tests/` directories at repository root (per `plan.md`)
- [X] T002 Create initial Korean guide header, target audience note, and POSIX/Git 2.23+ prerequisites in `docs/git-practice-guide.md` (citing `PracticeGuide` in `data-model.md`)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Establish automated GFM lint and structural verification before authoring user story content

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T003 [P] Write GFM/CommonMark lint tests enforcing Constitution Principle V rules (list code-fence indentation, no `*{3,}`, no `punctuation + ** + Korean particle`) in `tests/test_markdown_gfm.py`
- [X] T004 [P] Write base guide structure test harness (checking `PracticeGuide` sections and sequential `PracticeStep.step_number` `1..17` in `data-model.md`) in `tests/test_guide_structure.py`

**Checkpoint**: Foundation ready — user story implementation can now begin

---

## Phase 3: User Story 1 - Complete Core Local Git Workflow Step by Step (Priority: P1) 🎯 MVP

**Goal**: Deliver Steps 1–11 in `docs/git-practice-guide.md` covering identity setup, dedicated workspace creation, `init`, `01.txt`, `status`, `add`, `commit`, `diff`, update commit, `log`, and `commit --amend`

**Independent Test**: Run `tests/test_guide_structure.py` (US1 checks) and `tests/test_git_steps_e2e.py` (Steps 1–11 real `git` execution in an isolated temp directory)

### Tests for User Story 1 (Red-First)

- [X] T005 [P] [US1] Add US1 structural assertions for Steps 1–11 (`PracticeStep.step_number`, `PracticeStep.commands`, `PracticeStep.expected_observation`, `PracticeStep.checkpoint` in `data-model.md`) in `tests/test_guide_structure.py`
- [X] T006 [P] [US1] Write real `git` E2E test for Steps 1–11 (`PracticeWorkspace` `git-practice/`, `.git/`, `01.txt` transitions in `data-model.md`) with isolated `GIT_CONFIG_GLOBAL` in `tests/test_git_steps_e2e.py`

### Implementation for User Story 1

- [X] T007 [US1] Author Steps 1–7 (`git config --global` + existing-config check & `--local` note, `mkdir git-practice && cd git-practice`, `git init`, `01.txt`, `git status`, `git add`, `git commit`) with plain-Korean `PracticeStep.inline_glossary` (`data-model.md`) in `docs/git-practice-guide.md`
- [X] T008 [US1] Author Steps 8–11 (`git diff`, `01.txt` update commit with `git status` typo fix, `git log` / `git log --oneline`, `git commit --amend`) with `PracticeStep.expected_observation` and `PracticeStep.checkpoint` (`data-model.md`) in `docs/git-practice-guide.md`

**Checkpoint**: User Story 1 (Steps 1–11) is complete and passes GFM, structure, and real `git` E2E tests independently

---

## Phase 4: User Story 2 - Safely Undo Staging, Edits, and Commits (Priority: P2)

**Goal**: Deliver Steps 12–14 (`reset --soft`/`--hard`, `restore --staged`, `restore`) and the 4-scenario Panic Escape & Troubleshooting Guide in `docs/git-practice-guide.md`

**Independent Test**: Run `tests/test_guide_structure.py` (US2 checks) and `tests/test_git_steps_e2e.py` (Steps 12–14 + `git reflog` recovery in a temp repo)

### Tests for User Story 2 (Red-First)

- [X] T009 [P] [US2] Add US2 structural assertions for Steps 12–14 (`--hard` data-loss warning before command) and the 4-scenario Panic Escape Guide (`PracticeGuide` in `data-model.md`) in `tests/test_guide_structure.py`
- [X] T010 [P] [US2] Add real `git` E2E tests for Steps 12–14 (`reset --soft`, `reset --hard` + `git reflog` recovery, `restore --staged`, `restore`) in `tests/test_git_steps_e2e.py`

### Implementation for User Story 2

- [X] T011 [US2] Author Steps 12–14 (`git reset --soft`, `git reset --hard` with prominent data-loss warning and `git log --oneline` hash lookup, `git restore --staged 01.txt`, `git restore 01.txt`) in `docs/git-practice-guide.md`
- [X] T012 [US2] Author Panic Escape & Troubleshooting Guide (Vim `Esc`/`:q!`, `reset --hard` + `git reflog` nuance, `detached HEAD` exit, `.gitignore` + `git rm --cached`) in `docs/git-practice-guide.md`

**Checkpoint**: User Stories 1 and 2 both work and pass automated verification independently

---

## Phase 5: User Story 3 - Exclude Untracked Files with `.gitignore` & Next-Steps Preview (Priority: P3)

**Goal**: Deliver Steps 15–17 (`.gitignore` creation, `git add` exclusion verification, `gitignore.io`) and the conceptual Next-Steps Preview table in `docs/git-practice-guide.md`

**Independent Test**: Run `tests/test_guide_structure.py` (US3 checks) and `tests/test_git_steps_e2e.py` (Steps 15–17 `.gitignore` exclusion + `git rm --cached`)

### Tests for User Story 3 (Red-First)

- [X] T013 [P] [US3] Add US3 structural assertions for Steps 15–17 (`gitignore.io` URL) and Next-Steps Preview table (`PracticeGuide` in `data-model.md`) in `tests/test_guide_structure.py`
- [X] T014 [P] [US3] Add real `git` E2E tests for Steps 15–17 (`.gitignore` creation, `git add .` exclusion of ignored files/folders, `git rm --cached`) in `tests/test_git_steps_e2e.py`

### Implementation for User Story 3

- [X] T015 [US3] Author Steps 15–17 (creating `.gitignore`, verifying excluded files/folders do not appear in `git status`/`git add`, using `https://www.gitignore.io/`) in `docs/git-practice-guide.md`
- [X] T016 [US3] Author conceptual Next-Steps Preview table (`branch`/`switch`/`merge`, `stash`, `rebase`, `cherry-pick`, `remote`/`push`/`pull`) in `docs/git-practice-guide.md`

**Checkpoint**: All 3 user stories (17 steps + Panic Escape Guide + Next-Steps Preview) are complete

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final pedagogical clarity review, GFM compliance verification, and full quickstart validation

- [X] T017 Review `docs/git-practice-guide.md` for non-CS beginner readability, inline Korean glossary completeness, and zero command typos (Constitution Principle I)
- [X] T018 Run full `quickstart.md` validation (`python3 -m unittest discover -s tests -v`) and confirm all GFM lint, structure, and real `git` E2E tests pass

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies — start immediately
- **Foundational (Phase 2)**: Depends on Setup — BLOCKS all user stories
- **User Stories (Phase 3 → Phase 4 → Phase 5)**: Depend on Foundational phase; because all three stories edit `docs/git-practice-guide.md`, execute sequentially in priority order (`US1` → `US2` → `US3`) to avoid file merge conflicts
- **Polish (Phase 6)**: Depends on Phases 3–5 completion

### Within Each User Story

- Test tasks (`T005`/`T006`, `T009`/`T010`, `T013`/`T014`) MUST be written and confirmed failing (Red) before authoring the corresponding sections in `docs/git-practice-guide.md` (Green)
- Parallel `[P]` test tasks target distinct test files (`tests/test_guide_structure.py` vs. `tests/test_git_steps_e2e.py`) and can be written in parallel

### Parallel Example: Foundational & Story Tests

```bash
# Phase 2 parallel test creation:
Task: "T003 [P] Write GFM/CommonMark lint tests in tests/test_markdown_gfm.py"
Task: "T004 [P] Write base guide structure test harness in tests/test_guide_structure.py"

# Phase 3 (US1) parallel test creation:
Task: "T005 [P] [US1] Add US1 structural assertions in tests/test_guide_structure.py"
Task: "T006 [P] [US1] Write real git E2E test for Steps 1-11 in tests/test_git_steps_e2e.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1 (Setup) and Phase 2 (Foundational GFM + structure tests)
2. Complete Phase 3 (US1: Steps 1–11)
3. **STOP and VALIDATE**: Run `python3 -m unittest discover -s tests -v` to confirm Steps 1–11 pass GFM, structure, and real `git` E2E checks

### Incremental Delivery

1. Setup + Foundational → Validation harness ready
2. Add User Story 1 (Steps 1–11) → Validate independently (MVP)
3. Add User Story 2 (Steps 12–14 + Panic Escape Guide) → Validate independently
4. Add User Story 3 (Steps 15–17 + Next-Steps Preview) → Validate independently
5. Polish & final full-suite run (`T017`–`T018`)
