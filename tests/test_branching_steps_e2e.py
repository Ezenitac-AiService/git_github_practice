"""대단원 3단계 브랜치 전략(GitHub Flow, Git Flow, stash, rebase, cherry-pick, 복구)을 실제 git으로 검증하는 E2E 테스트 모듈."""

import os
from pathlib import Path
import subprocess
import tempfile
import unittest

from tests.test_git_steps_e2e import run_git


class TestBranchingStepsEndToEnd(unittest.TestCase):
    """임시 로컬 저장소에서 대단원 3단계의 모든 Git 명령과 위기 복구를 검증합니다."""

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

    def _init_lab_repo(self) -> Path:
        """2단계: 전용 실습 저장소(branch-lab)를 초기화하고 첫 커밋을 생성합니다."""
        lab = self.root / "branch-lab"
        lab.mkdir()
        run_git(["init", "-b", "main"], lab, self.env)
        (lab / "app.txt").write_text("v0.1 기본 골격\n", encoding="utf-8")
        run_git(["add", "app.txt"], lab, self.env)
        run_git(["commit", "-m", "초기화 : 기본 골격"], lab, self.env)
        return lab

    def test_us1_github_flow_merges_and_git_flow_lifecycle(self) -> None:
        # 3~4단계: GitHub Flow --no-ff vs --squash (+ 수동 커밋 & -D) 검증
        lab = self._init_lab_repo()

        # --no-ff 병합 (머지 커밋 1개 추가 + 브랜치 흔적 유지)
        run_git(["switch", "-c", "feature/header"], lab, self.env)
        (lab / "header.txt").write_text("상단 메뉴\n", encoding="utf-8")
        run_git(["add", "header.txt"], lab, self.env)
        run_git(["commit", "-m", "추가 : 상단 메뉴"], lab, self.env)
        run_git(["switch", "main"], lab, self.env)
        run_git(["merge", "--no-ff", "feature/header", "-m", "병합 : feature/header"], lab, self.env)
        run_git(["branch", "-d", "feature/header"], lab, self.env)

        # --squash 병합 (자동 커밋 안 됨 -> 수동 commit -> -d는 실패하고 -D로 삭제)
        run_git(["switch", "-c", "feature/footer"], lab, self.env)
        (lab / "footer.txt").write_text("하단 정보 1\n", encoding="utf-8")
        run_git(["add", "footer.txt"], lab, self.env)
        run_git(["commit", "-m", "작업중 : 하단 1"], lab, self.env)
        (lab / "footer.txt").write_text("하단 정보 완성\n", encoding="utf-8")
        run_git(["add", "footer.txt"], lab, self.env)
        run_git(["commit", "-m", "작업중 : 하단 2"], lab, self.env)

        run_git(["switch", "main"], lab, self.env)
        run_git(["merge", "--squash", "feature/footer"], lab, self.env)
        run_git(["commit", "-m", "기능 : 하단 정보 완성 (스쿼시)"], lab, self.env)

        failed_delete = subprocess.run(
            ["git", "branch", "-d", "feature/footer"],
            cwd=lab,
            env=self.env,
            text=True,
            capture_output=True,
        )
        self.assertNotEqual(failed_delete.returncode, 0)
        run_git(["branch", "-D", "feature/footer"], lab, self.env)

        # 6~10단계: Git Flow 수명주기 (develop, feature/*, release/v1.0.0 + tag -a, hotfix/v1.0.1)
        run_git(["switch", "-c", "develop"], lab, self.env)
        run_git(["switch", "-c", "feature/login", "develop"], lab, self.env)
        (lab / "login.txt").write_text("로그인 기능\n", encoding="utf-8")
        run_git(["add", "login.txt"], lab, self.env)
        run_git(["commit", "-m", "기능 : 로그인"], lab, self.env)
        run_git(["switch", "develop"], lab, self.env)
        run_git(["merge", "--no-ff", "feature/login", "-m", "병합 : feature/login"], lab, self.env)
        run_git(["branch", "-d", "feature/login"], lab, self.env)

        # release/v1.0.0 생성 -> 버전 파일 작성 -> main & develop 병합 + annotated tag
        run_git(["switch", "-c", "release/v1.0.0", "develop"], lab, self.env)
        (lab / "VERSION").write_text("1.0.0\n", encoding="utf-8")
        run_git(["add", "VERSION"], lab, self.env)
        run_git(["commit", "-m", "출시 준비 : v1.0.0"], lab, self.env)

        run_git(["switch", "main"], lab, self.env)
        run_git(["merge", "--no-ff", "release/v1.0.0", "-m", "출시 : v1.0.0"], lab, self.env)
        run_git(["tag", "-a", "v1.0.0", "-m", "공식 1.0.0 출시"], lab, self.env)

        run_git(["switch", "develop"], lab, self.env)
        run_git(["merge", "--no-ff", "release/v1.0.0", "-m", "동기화 : release/v1.0.0"], lab, self.env)
        run_git(["branch", "-d", "release/v1.0.0"], lab, self.env)

        # hotfix/v1.0.1 -> main에서 분기 -> 수정 -> main(v1.0.1 태그) & develop 양쪽 반영
        run_git(["switch", "-c", "hotfix/v1.0.1", "main"], lab, self.env)
        (lab / "VERSION").write_text("1.0.1\n", encoding="utf-8")
        run_git(["add", "VERSION"], lab, self.env)
        run_git(["commit", "-m", "긴급수정 : v1.0.1"], lab, self.env)

        run_git(["switch", "main"], lab, self.env)
        run_git(["merge", "--no-ff", "hotfix/v1.0.1", "-m", "긴급배포 : v1.0.1"], lab, self.env)
        run_git(["tag", "-a", "v1.0.1", "-m", "긴급 패치 1.0.1"], lab, self.env)

        run_git(["switch", "develop"], lab, self.env)
        run_git(["merge", "--no-ff", "hotfix/v1.0.1", "-m", "동기화 : hotfix/v1.0.1"], lab, self.env)
        run_git(["branch", "-d", "hotfix/v1.0.1"], lab, self.env)

        tags = run_git(["tag"], lab, self.env).stdout.splitlines()
        self.assertIn("v1.0.0", tags)
        self.assertIn("v1.0.1", tags)
        self.assertEqual((lab / "VERSION").read_text(encoding="utf-8").strip(), "1.0.1")

    def test_us2_stash_untracked_rebase_and_cherry_pick(self) -> None:
        # 11~16단계: git stash -u / list / pop, git rebase main (선형 이력), git cherry-pick 검증
        lab = self._init_lab_repo()

        # 11~12단계: 추적 파일 수정 + 미추적(untracked) 새 파일 생성 후 git stash -u 보관 및 pop 복구
        (lab / "app.txt").write_text("작업 중 수정\n", encoding="utf-8")
        (lab / "draft.txt").write_text("새로 만든 미추적 파일\n", encoding="utf-8")
        run_git(["stash", "-u", "-m", "임시보관 : 작업중 파일"], lab, self.env)
        self.assertEqual(run_git(["status", "--short"], lab, self.env).stdout.strip(), "")
        self.assertFalse((lab / "draft.txt").exists())

        stash_list = run_git(["stash", "list"], lab, self.env).stdout
        self.assertIn("임시보관 : 작업중 파일", stash_list)

        run_git(["stash", "pop"], lab, self.env)
        self.assertTrue((lab / "draft.txt").exists())
        run_git(["add", "."], lab, self.env)
        run_git(["commit", "-m", "저장 : 임시보관 작업 완료"], lab, self.env)

        # 14단계: 로컬 전용 기능 브랜치를 최신 main 위로 git rebase main 실행
        run_git(["switch", "-c", "feature/search"], lab, self.env)
        (lab / "search.txt").write_text("검색 기능\n", encoding="utf-8")
        run_git(["add", "search.txt"], lab, self.env)
        run_git(["commit", "-m", "기능 : 검색"], lab, self.env)

        run_git(["switch", "main"], lab, self.env)
        (lab / "docs.txt").write_text("공지 업데이트\n", encoding="utf-8")
        run_git(["add", "docs.txt"], lab, self.env)
        run_git(["commit", "-m", "문서 : 공지 업데이트"], lab, self.env)

        run_git(["switch", "feature/search"], lab, self.env)
        run_git(["rebase", "main"], lab, self.env)
        # rebase 후 부모 커밋이 현재 main인지 확인 (선형 이력)
        main_hash = run_git(["rev-parse", "main"], lab, self.env).stdout.strip()
        search_parent = run_git(["rev-parse", "HEAD~1"], lab, self.env).stdout.strip()
        self.assertEqual(search_parent, main_hash)

        # 16단계: 다른 브랜치의 특정 커밋 1개만 git cherry-pick으로 가져오기
        run_git(["switch", "-c", "feature/extra", "main"], lab, self.env)
        (lab / "extra_bugfix.txt").write_text("버그 패치\n", encoding="utf-8")
        run_git(["add", "extra_bugfix.txt"], lab, self.env)
        run_git(["commit", "-m", "수정 : 특정 버그 패치"], lab, self.env)
        target_hash = run_git(["rev-parse", "HEAD"], lab, self.env).stdout.strip()

        run_git(["switch", "main"], lab, self.env)
        run_git(["cherry-pick", target_hash], lab, self.env)
        self.assertTrue((lab / "extra_bugfix.txt").exists())

    def test_us3_panic_recovery_abort_reflog_and_stash_drop(self) -> None:
        # 4가지 패닉 복구(rebase --abort & reflog, stash pop 충돌 + drop, cherry-pick --abort) 검증
        lab = self._init_lab_repo()

        # 1) Rebase 충돌 -> git rebase --abort로 원상 복구 및 git reflog 확인
        run_git(["switch", "-c", "feature/conflict"], lab, self.env)
        (lab / "app.txt").write_text("feature 수정\n", encoding="utf-8")
        run_git(["add", "app.txt"], lab, self.env)
        run_git(["commit", "-m", "기능 : app 수정"], lab, self.env)
        pre_rebase_hash = run_git(["rev-parse", "HEAD"], lab, self.env).stdout.strip()

        run_git(["switch", "main"], lab, self.env)
        (lab / "app.txt").write_text("main 수정\n", encoding="utf-8")
        run_git(["add", "app.txt"], lab, self.env)
        run_git(["commit", "-m", "메인 : app 수정"], lab, self.env)

        run_git(["switch", "feature/conflict"], lab, self.env)
        rebase_fail = subprocess.run(
            ["git", "rebase", "main"], cwd=lab, env=self.env, text=True, capture_output=True
        )
        self.assertNotEqual(rebase_fail.returncode, 0)
        run_git(["rebase", "--abort"], lab, self.env)
        self.assertEqual(run_git(["rev-parse", "HEAD"], lab, self.env).stdout.strip(), pre_rebase_hash)
        self.assertIn(pre_rebase_hash[:7], run_git(["reflog"], lab, self.env).stdout)

        # 2) git stash pop 충돌 시 stash가 지워지지 않고 남아있음 -> 해결 후 stash drop
        run_git(["switch", "main"], lab, self.env)
        (lab / "app.txt").write_text("stash 임시 수정\n", encoding="utf-8")
        run_git(["stash"], lab, self.env)
        (lab / "app.txt").write_text("main 다른 수정\n", encoding="utf-8")
        run_git(["add", "app.txt"], lab, self.env)
        run_git(["commit", "-m", "메인 : 또 다른 수정"], lab, self.env)

        pop_fail = subprocess.run(
            ["git", "stash", "pop"], cwd=lab, env=self.env, text=True, capture_output=True
        )
        self.assertNotEqual(pop_fail.returncode, 0)
        # 충돌 시 stash가 자동 삭제되지 않고 남아 있음
        self.assertNotEqual(run_git(["stash", "list"], lab, self.env).stdout.strip(), "")
        (lab / "app.txt").write_text("충돌 수동 해결\n", encoding="utf-8")
        run_git(["add", "app.txt"], lab, self.env)
        run_git(["commit", "-m", "해결 : stash 충돌 정리"], lab, self.env)
        run_git(["stash", "drop"], lab, self.env)
        self.assertEqual(run_git(["stash", "list"], lab, self.env).stdout.strip(), "")

        # 3) git cherry-pick 충돌 -> git cherry-pick --abort로 깔끔하게 취소
        cp_fail = subprocess.run(
            ["git", "cherry-pick", pre_rebase_hash],
            cwd=lab,
            env=self.env,
            text=True,
            capture_output=True,
        )
        self.assertNotEqual(cp_fail.returncode, 0)
        run_git(["cherry-pick", "--abort"], lab, self.env)
        self.assertEqual((lab / "app.txt").read_text(encoding="utf-8"), "충돌 수동 해결\n")


if __name__ == "__main__":
    unittest.main()
