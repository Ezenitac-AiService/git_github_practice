"""교안의 모든 실습 단계가 실제 git CLI에서 정상 동작하는지 검증하는 E2E 테스트 모듈."""

import os
from pathlib import Path
import subprocess
import tempfile
import unittest


def run_git(args: list[str], cwd: Path, env: dict[str, str]) -> subprocess.CompletedProcess[str]:
    """격리된 환경에서 실제 git 명령을 실행하고 실패 시 즉시 예외를 발생시킵니다."""
    return subprocess.run(
        ["git", *args],
        cwd=cwd,
        env=env,
        text=True,
        capture_output=True,
        check=True,
    )


class TestGitStepsEndToEnd(unittest.TestCase):
    """임시 폴더에서 1~17단계 및 복구 시나리오를 실제 git으로 실행해 검증합니다."""

    def setUp(self) -> None:
        # 호스트 PC의 전역 ~/.gitconfig를 건드리지 않도록 임시 전역 설정 파일을 사용합니다.
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)
        self.global_config = self.root / ".gitconfig-global"
        self.env = os.environ.copy()
        self.env["GIT_CONFIG_GLOBAL"] = str(self.global_config)
        self.env["GIT_CONFIG_NOSYSTEM"] = "1"

    def tearDown(self) -> None:
        # 테스트 종료 후 임시 폴더를 깨끗이 정리합니다.
        self.temp_dir.cleanup()

    def _run_us1_steps_1_to_11(self) -> Path:
        """1~11단계(기본 로컬 Git 워크플로우)를 순서대로 실행하고 실습 폴더 경로를 반환합니다."""
        # 1단계: 사용자 이름·이메일 전역 설정 및 확인
        run_git(["config", "--global", "user.name", "홍길동"], self.root, self.env)
        run_git(["config", "--global", "user.email", "hong@example.com"], self.root, self.env)
        name_out = run_git(["config", "--global", "user.name"], self.root, self.env).stdout.strip()
        email_out = run_git(["config", "--global", "user.email"], self.root, self.env).stdout.strip()
        self.assertEqual(name_out, "홍길동")
        self.assertEqual(email_out, "hong@example.com")

        # 2단계: 전용 실습 폴더 생성
        workspace = self.root / "git-practice"
        workspace.mkdir()

        # 3단계: 저장소 초기화 (.git 폴더 생성 확인)
        run_git(["init"], workspace, self.env)
        self.assertTrue((workspace / ".git").is_dir())

        # 4단계: 01.txt 파일 생성
        target_file = workspace / "01.txt"
        target_file.write_text("첫 번째 실습 파일입니다.\n", encoding="utf-8")

        # 5단계: 추적되지 않은 파일(Untracked) 상태 확인
        status_untracked = run_git(["status", "--short"], workspace, self.env).stdout
        self.assertIn("?? 01.txt", status_untracked)

        # 6단계: 스테이징(git add) 및 상태 확인
        run_git(["add", "01.txt"], workspace, self.env)
        status_staged = run_git(["status", "--short"], workspace, self.env).stdout
        self.assertIn("A  01.txt", status_staged)

        # 7단계: 첫 번째 커밋
        run_git(["commit", "-m", "파일추가 : 01.txt"], workspace, self.env)

        # 8단계: 파일 수정 후 git diff로 변경 줄 확인
        with target_file.open("a", encoding="utf-8") as f:
            f.write("두 번째 줄 내용을 추가했습니다.\n")
        diff_out = run_git(["diff"], workspace, self.env).stdout
        self.assertIn("+두 번째 줄 내용을 추가했습니다.", diff_out)

        # 9단계: 수정된 파일 스테이징 및 두 번째 커밋 후 깨끗한 상태 확인
        run_git(["add", "01.txt"], workspace, self.env)
        run_git(["commit", "-m", "수정 : 01.txt"], workspace, self.env)
        clean_status = run_git(["status", "--short"], workspace, self.env).stdout.strip()
        self.assertEqual(clean_status, "")

        # 10단계: 커밋 이력 조회 (전체 및 한 줄 요약)
        log_oneline = run_git(["log", "--oneline"], workspace, self.env).stdout.strip().splitlines()
        self.assertEqual(len(log_oneline), 2)
        self.assertIn("수정 : 01.txt", log_oneline[0])

        # 11단계: 직전 커밋 메시지 수정 (git commit --amend)
        run_git(["commit", "--amend", "-m", "수정 : 01.txt (두 번째 줄 추가)"], workspace, self.env)
        amended_log = run_git(["log", "--oneline"], workspace, self.env).stdout.strip().splitlines()
        self.assertEqual(len(amended_log), 2)
        self.assertIn("수정 : 01.txt (두 번째 줄 추가)", amended_log[0])

        return workspace

    def test_us1_core_workflow_steps_1_to_11(self) -> None:
        # 1~11단계 전체 워크플로우가 오류 없이 동작하는지 검증합니다.
        workspace = self._run_us1_steps_1_to_11()
        self.assertTrue((workspace / "01.txt").exists())

    def test_us2_undo_and_reflog_recovery_steps_12_to_14(self) -> None:
        # 12~14단계(reset --soft/--hard, reflog 복구, restore --staged, restore)를 검증합니다.
        workspace = self._run_us1_steps_1_to_11()
        target_file = workspace / "01.txt"

        # 12단계-A: git reset --soft 로 직전 커밋만 되돌리고 스테이징 상태는 유지합니다.
        first_commit_hash = run_git(
            ["rev-list", "--max-parents=0", "HEAD"], workspace, self.env
        ).stdout.strip()
        second_commit_hash = run_git(["rev-parse", "HEAD"], workspace, self.env).stdout.strip()

        run_git(["reset", "--soft", first_commit_hash], workspace, self.env)
        staged_after_soft = run_git(["status", "--short"], workspace, self.env).stdout
        self.assertIn("M  01.txt", staged_after_soft)

        # 다시 커밋한 뒤 12단계-B: git reset --hard 및 git reflog 복구를 검증합니다.
        run_git(["commit", "-m", "수정 : 01.txt (재커밋)"], workspace, self.env)
        run_git(["reset", "--hard", first_commit_hash], workspace, self.env)
        self.assertEqual(target_file.read_text(encoding="utf-8"), "첫 번째 실습 파일입니다.\n")

        # reflog 에서 이전 커밋 해시(second_commit_hash)를 찾아 복구할 수 있는지 확인합니다.
        reflog_out = run_git(["reflog"], workspace, self.env).stdout
        self.assertIn(second_commit_hash[:7], reflog_out)
        run_git(["reset", "--hard", second_commit_hash], workspace, self.env)
        self.assertIn("두 번째 줄 내용을 추가했습니다.", target_file.read_text(encoding="utf-8"))

        # 13단계 & 14단계: git restore --staged 와 git restore 검증
        with target_file.open("a", encoding="utf-8") as f:
            f.write("취소할 임시 줄입니다.\n")
        run_git(["add", "01.txt"], workspace, self.env)
        self.assertIn("M  01.txt", run_git(["status", "--short"], workspace, self.env).stdout)

        run_git(["restore", "--staged", "01.txt"], workspace, self.env)
        self.assertIn(" M 01.txt", run_git(["status", "--short"], workspace, self.env).stdout)

        run_git(["restore", "01.txt"], workspace, self.env)
        self.assertEqual(run_git(["status", "--short"], workspace, self.env).stdout.strip(), "")
        self.assertNotIn("취소할 임시 줄입니다.", target_file.read_text(encoding="utf-8"))

    def test_us3_gitignore_and_rm_cached_steps_15_to_17(self) -> None:
        # 15~17단계(.gitignore 제외 동작 및 git rm --cached)를 검증합니다.
        workspace = self._run_us1_steps_1_to_11()

        # 15단계: .gitignore 파일 작성 (.env, *.log, secret_folder/ 제외)
        gitignore = workspace / ".gitignore"
        gitignore.write_text(".env\n*.log\nsecret_folder/\n", encoding="utf-8")

        # 제외 대상 파일/폴더와 일반 파일 생성
        (workspace / ".env").write_text("API_KEY=secret\n", encoding="utf-8")
        (workspace / "debug.log").write_text("log line\n", encoding="utf-8")
        secret_dir = workspace / "secret_folder"
        secret_dir.mkdir()
        (secret_dir / "token.txt").write_text("token\n", encoding="utf-8")
        (workspace / "notes.txt").write_text("일반 메모\n", encoding="utf-8")

        # 16단계: git status 및 git add . 실행 시 무시된 파일들이 잡히지 않는지 확인
        status_before_add = run_git(["status", "--short"], workspace, self.env).stdout
        self.assertNotIn(".env", status_before_add)
        self.assertNotIn("debug.log", status_before_add)
        self.assertNotIn("secret_folder", status_before_add)
        self.assertIn("?? .gitignore", status_before_add)
        self.assertIn("?? notes.txt", status_before_add)

        run_git(["add", "."], workspace, self.env)
        staged = run_git(["status", "--short"], workspace, self.env).stdout
        self.assertNotIn(".env", staged)
        self.assertNotIn("debug.log", staged)
        self.assertNotIn("secret_folder", staged)
        self.assertIn("A  .gitignore", staged)
        self.assertIn("A  notes.txt", staged)

        # 트러블슈팅 상황 4: 이미 커밋된 파일의 추적만 제거(git rm --cached) 검증
        run_git(["commit", "-m", "추가 : .gitignore 및 notes.txt"], workspace, self.env)
        run_git(["rm", "--cached", "notes.txt"], workspace, self.env)
        self.assertTrue((workspace / "notes.txt").exists())


if __name__ == "__main__":
    unittest.main()
