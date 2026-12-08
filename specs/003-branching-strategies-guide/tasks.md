---

description: "Task list for implementing and verifying the 17-step Korean Branching Strategies practice guide (Unit 3)"
---

# Tasks: Step-by-Step Branching Strategies Practice Guide (Unit 3)

**Input**: Design documents from `/specs/003-branching-strategies-guide/`
**Prerequisites**: `plan.md` (required), `spec.md` (required), `research.md`, `data-model.md`, `quickstart.md`

**Tests**: Automated `unittest` suites (`tests/test_markdown_gfm.py`, `tests/test_branching_guide_structure.py`, `tests/test_branching_steps_e2e.py`) are included per Constitution Principles III, IV, and V (written Red-first before implementing guide sections).

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., `US1`, `US2`, `US3`)
- Include exact file paths and `data-model.md` citations where constrained fields apply

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Initialize the Unit 3 consolidated guide skeleton

- [X] T001 Create initial Unit 3 Korean guide header, Unit 1 & Unit 2 prerequisite links, and Git 2.23+/POSIX prerequisites in `docs/branching-strategies-guide.md` (citing `BranchingGuide` in `data-model.md`)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Establish Unit 3 structural validation before authoring story content (`tests/test_markdown_gfm.py` already validates all `docs/*.md` automatically)

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T002 Write base Unit 3 structure test harness (checking `BranchingGuide.Required Sections`, sequential `BranchingPracticeStep.step_number` `1..17` in `data-model.md`, and absence of `git rebase -i` hands-on steps) in `tests/test_branching_guide_structure.py`

**Checkpoint**: Foundation ready — user story implementation can now begin

---

## Phase 3: User Story 1 - Compare Branching Strategies and Practice GitHub Flow & Git Flow (Priority: P1) 🎯 MVP

**Goal**: Deliver Steps 1–10 in `docs/branching-strategies-guide.md` covering GitHub Flow vs. Git Flow vs. Trunk-Based Development comparison, `--no-ff` vs. `--squash` (+ manual `commit` & `-D`), and full Git Flow lifecycle (`main` + `develop`, `feature/*`, `release/*` with `git tag -a`, `hotfix/*`)

**Independent Test**: Run `tests/test_branching_guide_structure.py` (US1 checks) and `tests/test_branching_steps_e2e.py` (Steps 1–10 real `git` execution)

### Tests for User Story 1 (Red-First)

- [X] T003 [P] [US1] Add US1 structural assertions for Steps 1–10 (`GitHub Flow`, `Git Flow`, `Trunk-Based Development`, `--no-ff`, `--squash`, `git branch -D`, `develop`, `release/`, `hotfix/`, `git tag -a`, `push origin`) in `tests/test_branching_guide_structure.py`
- [X] T004 [P] [US1] Write real `git` E2E tests for Steps 1–10 (`MultiBranchRepoState` GitHub Flow `--no-ff`/`--squash`+`-D` and Git Flow `feature/*`/`release/*`+`tag -a`/`hotfix/*` in `data-model.md`) with isolated `GIT_CONFIG_GLOBAL` in `tests/test_branching_steps_e2e.py`

### Implementation for User Story 1

- [X] T005 [US1] Author Steps 1–5 (3-strategy comparison table, `branch-lab` setup, `--no-ff` merge, `--squash` + manual `commit` + `git branch -D`, merge strategy comparison) including `BranchingPracticeStep.title`, `objective`, `inline_glossary`, `commands`, `expected_observation`, and `checkpoint` (`data-model.md`) in `docs/branching-strategies-guide.md`
- [X] T006 [US1] Author Steps 6–10 (Git Flow `main`+`develop`, `feature/*`, `release/v1.0.0`, `git tag -a v1.0.0` + separate tag push note, and `hotfix/v1.0.1` synced to `main` & `develop`) in `docs/branching-strategies-guide.md`

**Checkpoint**: User Story 1 (Steps 1–10) is complete and passes GFM, structure, and real `git` E2E tests independently

---

## Phase 4: User Story 2 - Handle Interruptions and History Tools (`stash`, `rebase`, `cherry-pick`) (Priority: P2)

**Goal**: Deliver Steps 11–17 in `docs/branching-strategies-guide.md` covering `git stash` (`-u`, `list`, `pop`/`apply`), `git rebase main` with the Golden Rule of Rebasing (and `--force-with-lease` note, excluding `-i`), `git cherry-pick`, and the 3-unit roadmap summary

**Independent Test**: Run `tests/test_branching_guide_structure.py` (US2 checks) and `tests/test_branching_steps_e2e.py` (Steps 11–17 `stash -u`/`pop`, `rebase main`, `cherry-pick`)

### Tests for User Story 2 (Red-First)

- [X] T007 [P] [US2] Add US2 structural assertions for Steps 11–17 (`git stash -u`, `git stash list`, `git stash pop`, Golden Rule warning before `git rebase main`, `--force-with-lease`, `git cherry-pick`) in `tests/test_branching_guide_structure.py`
- [X] T008 [P] [US2] Add real `git` E2E tests for Steps 11–17 (`MultiBranchRepoState` `stash -u`/`pop`, linear `rebase main`, and `cherry-pick` in `data-model.md`) in `tests/test_branching_steps_e2e.py`

### Implementation for User Story 2

- [X] T009 [US2] Author Steps 11–14 (`git stash` + `-u`, `stash list`/`pop`/`apply`, Golden Rule of Rebasing + `--force-with-lease` note, and `git rebase main`) in `docs/branching-strategies-guide.md`
- [X] T010 [US2] Author Steps 15–17 (`git log --oneline --graph --all` comparison, `git cherry-pick`, and 3-unit curriculum wrap-up & team rule selection) in `docs/branching-strategies-guide.md`

**Checkpoint**: User Stories 1 and 2 both work and pass automated verification independently

---

## Phase 5: User Story 3 - Recover Safely from Advanced Branching Panics (Priority: P3)

**Goal**: Deliver the 4-scenario Panic Escape & Troubleshooting Guide (`rebase --abort`/`--continue`, accidental rebase `reflog` recovery, `stash pop` conflict + `stash drop`, `cherry-pick --abort`/`--continue`) in `docs/branching-strategies-guide.md`

**Independent Test**: Run `tests/test_branching_guide_structure.py` (US3 checks) and `tests/test_branching_steps_e2e.py` (`rebase` conflict + `--abort` + `reflog`, `stash pop` conflict + `stash drop`, `cherry-pick` conflict + `--abort`)

### Tests for User Story 3 (Red-First)

- [X] T011 [P] [US3] Add US3 structural assertions for the 4 Panic Escape scenarios (`git rebase --abort`, `git reflog`, `git stash drop`, `git cherry-pick --abort`) in `tests/test_branching_guide_structure.py`
- [X] T012 [P] [US3] Add real `git` E2E tests for US3 (`MultiBranchRepoState` panic recovery flows in `data-model.md`) in `tests/test_branching_steps_e2e.py`

### Implementation for User Story 3

- [X] T013 [US3] Author the 4-scenario Panic Escape & Troubleshooting Guide (`rebase --abort`/`--continue`, `reflog` recovery, `stash pop` conflict + `stash drop`, `cherry-pick --abort`/`--continue`) in `docs/branching-strategies-guide.md`

**Checkpoint**: All 3 user stories (17 steps + Panic Escape Guide) are complete

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final pedagogical clarity review, GFM compliance verification, and full repository validation

- [X] T014 Review `docs/branching-strategies-guide.md` for non-CS beginner readability, inline Korean glossary completeness, and zero `git rebase -i` instructions (Constitution Principle I)
- [X] T015 Link `docs/branching-strategies-guide.md` cleanly from the Unit 3 preview note in `docs/github-practice-guide.md` (optional cross-unit navigation polish)
- [X] T016 Run full `quickstart.md` validation (`python3 -m unittest discover -s tests -v`) and confirm all Unit 1, Unit 2, and Unit 3 GFM, structure, and real `git` E2E tests pass

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies — start immediately
- **Foundational (Phase 2)**: Depends on Setup — BLOCKS all user stories
- **User Stories (Phase 3 → Phase 4 → Phase 5)**: Depend on Foundational phase; execute sequentially (`US1` → `US2` → `US3`) since all write to `docs/branching-strategies-guide.md`
- **Polish (Phase 6)**: Depends on Phases 3–5 completion

### Within Each User Story

- Test tasks (`T003`/`T004`, `T007`/`T008`, `T011`/`T012`) MUST be written and confirmed failing (Red) before authoring the corresponding sections in `docs/branching-strategies-guide.md` (Green)
- Parallel `[P]` test tasks target distinct test files (`tests/test_branching_guide_structure.py` vs. `tests/test_branching_steps_e2e.py`)

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1 (Setup) and Phase 2 (Foundational structure harness)
2. Complete Phase 3 (US1: Steps 1–10)
3. **STOP and VALIDATE**: Run `python3 -m unittest discover -s tests -v`

### Incremental Delivery

1. Setup + Foundational → Validation harness ready
2. Add User Story 1 (Steps 1–10) → Validate independently (MVP)
3. Add User Story 2 (Steps 11–17) → Validate independently
4. Add User Story 3 (Panic Escape Guide) → Validate independently
5. Polish & final full-suite run (`T014`–`T016`)
