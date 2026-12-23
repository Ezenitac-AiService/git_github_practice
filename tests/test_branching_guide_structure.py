"""대단원 3단계 브랜치 전략 교안 마크다운 문서의 구조, 안전 안내, 17단계 구성을 검증하는 테스트 모듈."""

from pathlib import Path
import re
import unittest

GUIDE_PATH = Path(__file__).resolve().parent.parent / "docs" / "branching-strategies-guide.md"
STEP_HEADING_RE = re.compile(r"^###\s+(\d+)단계\s*[:.]\s*.+$", re.MULTILINE)


class TestBranchingGuideStructure(unittest.TestCase):
    """브랜치 전략 실습 교안의 기본 구조와 단계 번호 연속성을 검증합니다."""

    def setUp(self) -> None:
        # 테스트마다 교안 원문을 읽어옵니다.
        self.assertTrue(GUIDE_PATH.exists(), f"교안 파일이 없습니다: {GUIDE_PATH}")
        self.content = GUIDE_PATH.read_text(encoding="utf-8")

    def test_has_title_prerequisites_and_no_interactive_rebase(self) -> None:
        # 문서 제목, 준비사항, 그리고 입문자 부담이 큰 'git rebase -i' 실습 제외 여부를 확인합니다.
        self.assertIn("# ", self.content)
        self.assertIn("시작 전 준비사항", self.content)
        self.assertIn("2.23", self.content)
        self.assertNotIn("git rebase -i", self.content)

    def test_has_all_17_sequential_steps(self) -> None:
        # 1단계부터 17단계까지 빠짐없이 순서대로 존재하는지 확인합니다.
        found_numbers = [int(num) for num in STEP_HEADING_RE.findall(self.content)]
        self.assertEqual(
            found_numbers,
            list(range(1, 18)),
            f"1~17단계가 순서대로 구성되어야 합니다. 현재 검출된 단계: {found_numbers}",
        )

    def test_us1_steps_1_to_10_strategies_and_git_flow(self) -> None:
        # 1~10단계의 3대 전략 비교, --no-ff/--squash+-D, Git Flow 수명주기 및 tag -a 항목을 확인합니다.
        required_snippets = [
            "GitHub Flow",
            "Git Flow",
            "Trunk-Based Development",
            "mkdir branch-lab",
            "git merge --no-ff",
            "git merge --squash",
            "git branch -D",
            "develop",
            "release/v1.0.0",
            "git tag -a v1.0.0",
            "git push origin v1.0.0",
            "hotfix/v1.0.1",
            "확인 포인트",
        ]
        for snippet in required_snippets:
            self.assertIn(snippet, self.content, f"US1 필수 항목 누락: {snippet}")

    def test_us2_steps_11_to_17_stash_rebase_cherry_pick(self) -> None:
        # 11~17단계의 stash -u, rebase 황금률, --force-with-lease, cherry-pick, 3단원 정리를 확인합니다.
        required_snippets = [
            "git stash -u",
            "git stash list",
            "git stash pop",
            "git stash apply",
            "황금률",
            "--force-with-lease",
            "git rebase main",
            "git log --oneline --graph --all",
            "git cherry-pick",
        ]
        for snippet in required_snippets:
            self.assertIn(snippet, self.content, f"US2 필수 항목 누락: {snippet}")

        # rebase 황금률 경고가 실제 git rebase main 명령보다 먼저 나오는지 확인합니다.
        golden_idx = self.content.find("황금률")
        rebase_idx = self.content.find("git rebase main")
        self.assertNotEqual(golden_idx, -1)
        self.assertNotEqual(rebase_idx, -1)
        self.assertLess(golden_idx, rebase_idx, "황금률 경고가 git rebase main보다 먼저 나와야 합니다.")

    def test_us3_panic_escape_guide(self) -> None:
        # 4가지 위기 탈출 시나리오(rebase abort/continue, reflog, stash drop, cherry-pick abort/continue)를 확인합니다.
        required_snippets = [
            "패닉 탈출",
            "git rebase --abort",
            "git rebase --continue",
            "git reflog",
            "git stash drop",
            "git cherry-pick --abort",
            "git cherry-pick --continue",
        ]
        for snippet in required_snippets:
            self.assertIn(snippet, self.content, f"US3 필수 항목 누락: {snippet}")


if __name__ == "__main__":
    unittest.main()
