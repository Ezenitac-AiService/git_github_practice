"""대단원 2단계 GitHub 원격 연결·브랜치·PR·충돌 해결을 로컬 bare 저장소로 검증하는 E2E 테스트 모듈."""

import os
from pathlib import Path
import tempfile
import unittest

from tests.test_git_steps_e2e import run_git


class TestGitHubStepsEndToEnd(unittest.TestCase):
    """임시 폴더의 실제 git init --bare 원격 저장소를 이용해 1~17단계 및 복구를 검증합니다."""

    def setUp(self) -> None:
        # 호스트 PC의 전역 ~/.gitconfig를 건드리지 않도록 격리된 전역 설정을 사용합니다.
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)
        self.global_config = self.root / ".gitconfig-global"
        self.env = os.environ.copy()
        self.env["GIT_CONFIG_GLOBAL"] = str(self.global_config)
        self.env["GIT_CONFIG_NOSYSTEM"] = "1"
        run_git(["config", "--global", "user.name", "홍길동"], self.root, self.env)
        run_git(["config", "--global", "user.email", "hong@example.com"], self.root, self.env)

    def tearDown(self) -> None:
        # 테스트 종료 후 임시 디렉터리를 정리합니다.
        self.temp_dir.cleanup()

    def _create_bare_remote(self, name: str) -> Path:
        """GitHub 빈 원격 저장소 역할을 할 로컬 bare 저장소를 생성합니다."""
        remote_dir = self.root / f"{name}.git"
        remote_dir.mkdir()
        run_git(["init", "--bare", "--initial-branch=main"], remote_dir, self.env)
        return remote_dir

    def test_us1_remote_connect_init_clone_and_sync_steps_1_to_9(self) -> None:
        # 3단계: 기존 로컬 저장소(git-practice)를 새 원격 저장소에 연결 후 첫 push
        remote_one = self._create_bare_remote("origin-one")
        local_one = self.root / "git-practice"
        local_one.mkdir()
        run_git(["init"], local_one, self.env)
        (local_one / "01.txt").write_text("첫 번째 실습 파일입니다.\n", encoding="utf-8")
        run_git(["add", "01.txt"], local_one, self.env)
        run_git(["commit", "-m", "파일추가 : 01.txt"], local_one, self.env)
        run_git(["remote", "add", "origin", str(remote_one)], local_one, self.env)
        run_git(["branch", "-M", "main"], local_one, self.env)
        run_git(["push", "-u", "origin", "main"], local_one, self.env)

        # 4단계: 새 폴더(ex02)에서 README.md 생성·초기화·연결·push
        remote_two = self._create_bare_remote("ex02")
        local_two = self.root / "ex02"
        local_two.mkdir()
        (local_two / "README.md").write_text("# ex02\n", encoding="utf-8")
        run_git(["init"], local_two, self.env)
        run_git(["add", "README.md"], local_two, self.env)
        run_git(["commit", "-m", "first commit"], local_two, self.env)
        run_git(["branch", "-M", "main"], local_two, self.env)
        run_git(["remote", "add", "origin", str(remote_two)], local_two, self.env)
        run_git(["push", "-u", "origin", "main"], local_two, self.env)

        # 5단계: 상위 폴더(self.root)에서 중첩 없이 git clone 실행
        cloned_dir = self.root / "cloned-ex02"
        run_git(["clone", str(remote_two), str(cloned_dir)], self.root, self.env)
        self.assertTrue((cloned_dir / "README.md").exists())

        # 6단계: git remote -v / remove / add 확인
        remote_v = run_git(["remote", "-v"], cloned_dir, self.env).stdout
        self.assertIn("origin", remote_v)
        run_git(["remote", "remove", "origin"], cloned_dir, self.env)
        self.assertEqual(run_git(["remote", "-v"], cloned_dir, self.env).stdout.strip(), "")
        run_git(["remote", "add", "origin", str(remote_two)], cloned_dir, self.env)

        # 7~8단계: git pull origin main 후 수정·커밋·push 동기화
        run_git(["pull", "origin", "main"], cloned_dir, self.env)
        with (cloned_dir / "README.md").open("a", encoding="utf-8") as f:
            f.write("원격 동기화 테스트\n")
        run_git(["add", "README.md"], cloned_dir, self.env)
        run_git(["commit", "-m", "수정 : README.md"], cloned_dir, self.env)
        run_git(["push", "-u", "origin", "main"], cloned_dir, self.env)

        # 다른 작업자(local_two)가 pull 시 최신 변경이 반영되는지 확인
        run_git(["pull", "origin", "main"], local_two, self.env)
        self.assertIn("원격 동기화 테스트", (local_two / "README.md").read_text(encoding="utf-8"))

    def test_us2_branch_pr_merge_and_cleanup_steps_10_to_17(self) -> None:
        # 10~17단계: 브랜치 생성·전환·push, PR 병합 시뮬레이션, main pull 및 브랜치 삭제 검증
        bare_origin = self._create_bare_remote("collab-repo")
        seed = self.root / "seed"
        seed.mkdir()
        run_git(["init", "--initial-branch=main"], seed, self.env)
        (seed / "README.md").write_text("# 협업 실습\n", encoding="utf-8")
        run_git(["add", "README.md"], seed, self.env)
        run_git(["commit", "-m", "초기 커밋"], seed, self.env)
        run_git(["remote", "add", "origin", str(bare_origin)], seed, self.env)
        run_git(["push", "-u", "origin", "main"], seed, self.env)

        # 작업자 A 복제 후 11~13단계: 기능 브랜치 생성·전환·커밋·push
        worker_a = self.root / "worker-a"
        run_git(["clone", str(bare_origin), str(worker_a)], self.root, self.env)
        run_git(["branch", "feature/intro"], worker_a, self.env)
        run_git(["switch", "feature/intro"], worker_a, self.env)
        (worker_a / "intro.txt").write_text("자기소개 페이지 초안\n", encoding="utf-8")
        run_git(["add", "intro.txt"], worker_a, self.env)
        run_git(["commit", "-m", "추가 : intro.txt"], worker_a, self.env)
        run_git(["push", "-u", "origin", "feature/intro"], worker_a, self.env)

        # 14~15단계: GitHub PR 병합 시뮬레이션 (관리자 클론에서 main에 feature/intro 병합 후 push)
        maintainer = self.root / "maintainer"
        run_git(["clone", str(bare_origin), str(maintainer)], self.root, self.env)
        run_git(["fetch", "origin", "feature/intro"], maintainer, self.env)
        run_git(["merge", "--no-ff", "origin/feature/intro", "-m", "Merge PR: feature/intro"], maintainer, self.env)
        run_git(["push", "origin", "main"], maintainer, self.env)

        # 16~17단계: 작업자 A가 main으로 복귀 후 pull 및 완료된 로컬 브랜치 삭제
        run_git(["switch", "main"], worker_a, self.env)
        run_git(["pull", "origin", "main"], worker_a, self.env)
        self.assertTrue((worker_a / "intro.txt").exists())
        run_git(["branch", "-d", "feature/intro"], worker_a, self.env)
        branches = run_git(["branch"], worker_a, self.env).stdout
        self.assertNotIn("feature/intro", branches)

    def test_us3_conflict_resolution_and_main_commit_rescue(self) -> None:
        # 트러블슈팅 시나리오: push 거절 -> 병합 충돌 해결 -> main 실수 커밋 분리를 검증합니다.
        bare_origin = self._create_bare_remote("conflict-repo")
        seed = self.root / "seed"
        seed.mkdir()
        run_git(["init", "--initial-branch=main"], seed, self.env)
        (seed / "app.txt").write_text("line1=hello\n", encoding="utf-8")
        run_git(["add", "app.txt"], seed, self.env)
        run_git(["commit", "-m", "초기 커밋"], seed, self.env)
        run_git(["remote", "add", "origin", str(bare_origin)], seed, self.env)
        run_git(["push", "-u", "origin", "main"], seed, self.env)

        # 두 작업자가 동시에 같은 줄을 수정해 충돌 상황을 만듭니다.
        dev_a = self.root / "dev-a"
        dev_b = self.root / "dev-b"
        run_git(["clone", str(bare_origin), str(dev_a)], self.root, self.env)
        run_git(["clone", str(bare_origin), str(dev_b)], self.root, self.env)

        (dev_a / "app.txt").write_text("line1=from-A\n", encoding="utf-8")
        run_git(["add", "app.txt"], dev_a, self.env)
        run_git(["commit", "-m", "A 수정"], dev_a, self.env)
        run_git(["push", "origin", "main"], dev_a, self.env)

        (dev_b / "app.txt").write_text("line1=from-B\n", encoding="utf-8")
        run_git(["add", "app.txt"], dev_b, self.env)
        run_git(["commit", "-m", "B 수정"], dev_b, self.env)

        # pull 없이 push 시 non-fast-forward 거절 확인
        import subprocess
        rejected = subprocess.run(
            ["git", "push", "origin", "main"],
            cwd=dev_b,
            env=self.env,
            text=True,
            capture_output=True,
        )
        self.assertNotEqual(rejected.returncode, 0)
        self.assertIn("rejected", rejected.stderr)

        # pull 시 실제 충돌 마커(<<<<<<<, =======, >>>>>>>)가 생성되는지 확인
        pull_conflict = subprocess.run(
            ["git", "pull", "--no-rebase", "origin", "main"],
            cwd=dev_b,
            env=self.env,
            text=True,
            capture_output=True,
        )
        self.assertNotEqual(pull_conflict.returncode, 0)
        conflict_text = (dev_b / "app.txt").read_text(encoding="utf-8")
        self.assertIn("<<<<<<<", conflict_text)
        self.assertIn("=======", conflict_text)
        self.assertIn(">>>>>>>", conflict_text)

        # 충돌 해결 후 커밋 및 재-push 성공 확인
        (dev_b / "app.txt").write_text("line1=merged-A-and-B\n", encoding="utf-8")
        run_git(["add", "app.txt"], dev_b, self.env)
        run_git(["commit", "-m", "충돌 해결"], dev_b, self.env)
        run_git(["push", "origin", "main"], dev_b, self.env)

        # 상황 3: main에 실수로 커밋했을 때 새 브랜치로 분리 후 main 복구 검증
        (dev_a / "hotfix.txt").write_text("실수로 main에 커밋\n", encoding="utf-8")
        run_git(["add", "hotfix.txt"], dev_a, self.env)
        run_git(["commit", "-m", "실수 커밋"], dev_a, self.env)

        run_git(["switch", "-c", "feature/rescue"], dev_a, self.env)
        run_git(["switch", "main"], dev_a, self.env)
        run_git(["reset", "--hard", "origin/main"], dev_a, self.env)
        self.assertFalse((dev_a / "hotfix.txt").exists())
        run_git(["switch", "feature/rescue"], dev_a, self.env)
        self.assertTrue((dev_a / "hotfix.txt").exists())


if __name__ == "__main__":
    unittest.main()
