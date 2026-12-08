# Research: Step-by-Step Git Practice Guide

**Feature**: `001-git-step-by-step-guide` | **Date**: 2026-12-07

## 1. Curriculum Structure & `git.txt` Alignment

- **Decision**: Organize the guide as a single consolidated Korean Markdown document at `docs/git-practice-guide.md`, renumbering the 14 topics from `git.txt` plus 3 essential Pro Git Chapter 2 beginner steps into 17 sequential steps, followed by a Panic Escape & Troubleshooting Guide and a Next-Steps Preview table.
- **Rationale**:
  - Verified against `git-scm.com/book/en/v2` (Pro Git Chapter 2: *Recording Changes to the Repository*, *Viewing the Commit History*, *Undoing Things*): beginners need a dedicated practice folder before `git init` (to prevent initializing `$HOME`), `git diff` to inspect line changes before committing, and `git commit --amend` to fix recent commit typos.
  - Consolidating into one file (`docs/git-practice-guide.md`) matches the `/speckit-clarify` decision and avoids context-switching overhead for non-CS trainees.
- **Alternatives considered**:
  - Splitting into 3 files (`1-8`, `9-11`, `12-14`) + `README.md` (rejected during clarification in favor of a single linear flow).
  - Keeping strict 1–14 numbering and bolting on extras as unnumbered sidebars (rejected during clarification in favor of sequential 1–17 renumbering).

## 2. 17-Step Mapping (`git.txt` + Pro Git Ch. 2)

| New Step | Source | Topic | Key Commands |
|---|---|---|---|
| Step 1 | `git.txt` #1 | Check & configure Git identity (`--global`, `--local` note) | `git config --global --list`, `git config --global user.name`, `user.email` |
| Step 2 | Pro Git Ch. 2 | Create & enter dedicated practice directory | `mkdir git-practice && cd git-practice` |
| Step 3 | `git.txt` #2 | Initialize local repository | `git init` |
| Step 4 | `git.txt` #3 | Create first practice file (`01.txt`) | `cat << 'EOF' > 01.txt` |
| Step 5 | `git.txt` #4 | Inspect untracked file status | `git status` |
| Step 6 | `git.txt` #5 | Stage file for commit & verify | `git add 01.txt`, `git status` |
| Step 7 | `git.txt` #6 | Record first commit | `git commit -m "파일추가 : 01.txt"` |
| Step 8 | Pro Git Ch. 2 | Modify `01.txt` & inspect line diff | `cat << 'EOF' >> 01.txt`, `git diff` |
| Step 9 | `git.txt` #7 | Stage, commit update, & verify clean status (`git status` typo fixed) | `git add 01.txt`, `git commit -m "수정 : 01.txt"`, `git status` |
| Step 10 | `git.txt` #8 | View commit history (full & one-line) | `git log`, `git log --oneline` |
| Step 11 | Pro Git Ch. 2 | Fix latest commit message or forgotten file | `git commit --amend -m "..."` |
| Step 12 | `git.txt` #9 | Roll back commits (`--soft` vs. `--hard` with warning) | `git reset --soft <hash>`, `git reset --hard <hash>` |
| Step 13 | `git.txt` #10 | Unstage a staged file | `git restore --staged 01.txt` |
| Step 14 | `git.txt` #11 | Discard working-directory edits | `git restore 01.txt` |
| Step 15 | `git.txt` #12 | Create `.gitignore` with exclusion patterns | `cat << 'EOF' > .gitignore` |
| Step 16 | `git.txt` #13 | Verify ignored files/folders are excluded from `git add` | `git status`, `git add .`, `git status` |
| Step 17 | `git.txt` #14 | Generate `.gitignore` templates via `gitignore.io` | `https://www.gitignore.io/` |

## 3. Terminal & Command Verification Strategy

- **Decision**: Use unified POSIX shell commands (`mkdir`, `cd`, `cat << 'EOF'`, `touch`) compatible with Windows Git Bash, macOS Terminal, and Linux Bash, and verify all 17 steps against real `git` (`2.55.0` locally) using Python `unittest` (`tests/test_git_steps_e2e.py`) with `tempfile.TemporaryDirectory()` and isolated `GIT_CONFIG_GLOBAL`.
- **Rationale**:
  - `pytest` is not installed in the system Python (`3.14.8`), whereas standard-library `unittest` + `subprocess` + `tempfile` requires zero external dependencies and runs real `git` commands without mocking (Constitution Principle III).
  - Isolating `GIT_CONFIG_GLOBAL` via environment variable during tests ensures Step 1 tests never mutate the developer's host `~/.gitconfig`.
- **Alternatives considered**:
  - Installing `pytest` via pip (unnecessary dependency for simple file/subprocess assertions).
  - Mocking `git` CLI output (prohibited by Constitution Principle III).

## 4. Markdown GFM/CommonMark Linting Strategy

- **Decision**: Implement a deterministic Python `unittest` lint suite (`tests/test_markdown_gfm.py`) enforcing all three Constitution Principle V Markdown rules:
  1. Fenced code blocks inside list items must preserve list indentation on every line or sit at 0-space indentation.
  2. Zero `*{3,}` or nested emphasis.
  3. Zero closing `**` immediately preceded by punctuation (`)`, `"`, `'`, `` ` ``, `.`, `%`, etc.) and immediately followed by a Korean character (Hangul syllable/Jamo) or word character.
- **Rationale**: Automated lint enforcement satisfies the Markdown GFM Gate in the Constitution without requiring Node.js/markdownlint installations.
- **Alternatives considered**:
  - Manual visual inspection only (error-prone and violates the automated Markdown GFM Gate).
