# Research: Step-by-Step GitHub & Collaboration Practice Guide

**Feature**: `002-github-step-by-step-guide` | **Date**: 2026-12-08

## 1. Curriculum Decomposition (`23_github` + Official GitHub Docs)

- **Decision**: Organize the deliverable as a single consolidated Korean Markdown guide at `docs/github-practice-guide.md` with 17 sequential steps across 3 parts, followed by a 4-scenario Panic Escape & Troubleshooting Guide and a conceptual Unit 3 (Branching Strategies) preview table.
- **Rationale**:
  - `docs.github.com` confirms password authentication for HTTPS Git was removed; learners need a dedicated authentication step (Git Credential Manager browser login & PAT concept, with a security warning against embedding tokens in URLs) before their first `git push`.
  - Decomposing `23_github/github.md` and `23_github/협업.md` into 17 single-concept steps matches the pacing of Unit 1 (`docs/git-practice-guide.md`) and avoids cognitive overload for non-CS trainees.
  - Explicit guards against checking "Add a README file" when creating a new GitHub repo and against running `git clone` inside an existing `.git` directory prevent the two most common beginner failures.
- **Alternatives considered**:
  - Keeping `23_github/github.md` and `23_github/협업.md` as two separate coarse guides (rejected during `/speckit-clarify` in favor of a single consolidated 16–18 step guide).

## 2. 17-Step Curriculum Mapping

| Step | Source | Topic | Key Commands / UI Actions |
|---|---|---|---|
| Step 1 | GitHub Docs | HTTPS authentication prep (GCM / PAT + no-token-in-URL warning) | Git Credential Manager / PAT overview |
| Step 2 | `github.md` | Create an **empty** GitHub repository (leave README/`.gitignore` unchecked) | GitHub Web UI: `+` → `New repository` |
| Step 3 | `github.md` | Connect existing local repo (`git-practice`) & initial push | `git remote add origin`, `git branch -M main`, `git push -u origin main` |
| Step 4 | `github.md` | Initialize brand-new local repo (`ex02`) & push to new GitHub repo | `echo "# ex02" >> README.md`, `git init`, `git add`, `git commit`, `git branch -M main`, `git remote add`, `git push -u` |
| Step 5 | `github.md` | Clone existing GitHub repo into a non-nested folder (`cd ..` first) | `cd ..`, `<> Code` → `HTTPS`, `git clone <URL>` |
| Step 6 | `github.md` | Inspect, remove, and re-add remote (`origin` convention) | `git remote -v`, `git remote remove origin`, `git remote add origin` |
| Step 7 | `github.md` | Pull latest remote changes before starting work | `git pull origin main` |
| Step 8 | `github.md` | Edit, stage, commit, and push local changes | `git add`, `git commit`, `git push -u origin main` |
| Step 9 | `github.md` | Understand `push` rejection (`fetch first`) & `pull`-before-`push` rule | Why `pull` precedes `push` |
| Step 10 | `협업.md` | Invite/accept collaborators (with solo self-study skip note) | GitHub Web UI: `Settings` → `Collaborators` → `Add people` |
| Step 11 | `협업.md` | Protect `main` and create a feature branch | `git branch <name>`, `git branch` |
| Step 12 | `협업.md` + GitHub Docs | Switch to the feature branch (`git switch -c` shortcut noted) | `git switch <name>` |
| Step 13 | `협업.md` | Commit on the feature branch and push branch to GitHub | `git add`, `git commit`, `git push -u origin <name>` |
| Step 14 | `협업.md` | Open a Pull Request on GitHub | GitHub Web UI: `Compare & pull request` (`base: main`) |
| Step 15 | `협업.md` | Code review (`+` line comment) and merge PR into `main` | GitHub Web UI: `Files changed` `+`, `Merge pull request` |
| Step 16 | `협업.md` | Switch back to local `main` and pull merged updates | `git switch main`, `git pull origin main` |
| Step 17 | `협업.md` | Delete merged local feature branch | `git branch -d <name>`, `git branch` |

## 3. Deterministic Remote Testing Strategy (Constitution Principle III)

- **Decision**: Verify all remote, clone, pull, push, branch, PR-merge, conflict-resolution, and branch-rescue workflows in `tests/test_github_steps_e2e.py` using real `git` CLI subprocesses, `tempfile.TemporaryDirectory()`, isolated `GIT_CONFIG_GLOBAL`, and real local bare repositories (`git init --bare`) as `origin`.
- **Rationale**:
  - Satisfies Constitution Principle III (v1.1.0) without requiring live GitHub network credentials or mutating host `~/.gitconfig`.
  - Simulates two collaborators (Author A and Author B) pushing to the same bare `origin` repository to deterministically trigger `rejected (fetch first)` and real `<<<<<<<` / `=======` / `>>>>>>>` merge conflict markers.
- **Alternatives considered**:
  - Mocking `git` CLI responses (prohibited by Constitution Principle III).
  - Requiring live GitHub PATs in CI/local runs (flaky and unsafe for automated deterministic tests).

## 4. Shared GFM Lint Reuse

- **Decision**: Parameterize `tests/test_markdown_gfm.py` to validate all learner guides under `docs/` (`docs/git-practice-guide.md` and `docs/github-practice-guide.md`) using the existing `find_gfm_violations` helper.
- **Rationale**: Prevents code duplication while enforcing Constitution Principle V's Markdown GFM Gate across both Unit 1 and Unit 2 guides.
