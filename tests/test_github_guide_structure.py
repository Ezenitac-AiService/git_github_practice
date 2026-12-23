"""대단원 2단계 GitHub 교안 마크다운 문서의 구조, 안전 안내, 17단계 구성을 검증하는 테스트 모듈."""

from pathlib import Path
import re
import unittest

GUIDE_PATH = Path(__file__).resolve().parent.parent / "docs" / "github-practice-guide.md"
STEP_HEADING_RE = re.compile(r"^###\s+(\d+)단계\s*[:.]\s*.+$", re.MULTILINE)
PNG_IMAGE_RE = re.compile(r"!\[[^\]]*\]\([^)]*\.png[^)]*\)", re.IGNORECASE)


class TestGitHubGuideStructure(unittest.TestCase):
    """GitHub 실습 교안의 기본 구조와 단계 번호 연속성을 검증합니다."""

    def setUp(self) -> None:
        # 테스트마다 교안 원문을 읽어옵니다.
        self.assertTrue(GUIDE_PATH.exists(), f"교안 파일이 없습니다: {GUIDE_PATH}")
        self.content = GUIDE_PATH.read_text(encoding="utf-8")

    def test_has_title_prerequisites_and_no_png_links(self) -> None:
        # 문서 제목, 준비사항(Git 2.23+·POSIX·GitHub), .png 이미지 링크 부재를 확인합니다.
        self.assertIn("# ", self.content)
        self.assertIn("시작 전 준비사항", self.content)
        self.assertIn("2.23", self.content)
        self.assertIsNone(
            PNG_IMAGE_RE.search(self.content),
            ".gitignore에서 *.png를 제외하므로 깨진 .png 이미지 링크를 넣으면 안 됩니다.",
        )

    def test_has_all_17_sequential_steps(self) -> None:
        # 1단계부터 17단계까지 빠짐없이 순서대로 존재하는지 확인합니다.
        found_numbers = [int(num) for num in STEP_HEADING_RE.findall(self.content)]
        self.assertEqual(
            found_numbers,
            list(range(1, 18)),
            f"1~17단계가 순서대로 구성되어야 합니다. 현재 검출된 단계: {found_numbers}",
        )

    def test_us1_steps_1_to_9_remote_and_sync_content(self) -> None:
        # 1~9단계의 인증, 빈 저장소 경고, 연결·복제·동기화 필수 항목을 확인합니다.
        required_snippets = [
            "Git Credential Manager",
            "Personal Access Token",
            "토큰을 직접 넣지 마세요",
            "Add a README file",
            "git remote add origin",
            "git branch -M main",
            "git push -u origin main",
            "ex02",
            "README.md",
            "cd ..",
            "git clone",
            "git remote -v",
            "git remote remove",
            "git pull origin main",
            "rejected",
            "확인 포인트",
        ]
        for snippet in required_snippets:
            self.assertIn(snippet, self.content, f"US1 필수 항목 누락: {snippet}")

    def test_us2_steps_10_to_17_collaboration_and_pr_content(self) -> None:
        # 10~17단계의 1인/2인 협업 분기, 브랜치, PR, 코드 리뷰, 병합 후 정리 항목을 확인합니다.
        required_snippets = [
            "Collaborators",
            "혼자 실습할 때",
            "git branch",
            "git switch",
            "git switch -c",
            "Pull Request",
            "Compare & pull request",
            "Merge pull request",
            "git switch main",
            "git branch -d",
        ]
        for snippet in required_snippets:
            self.assertIn(snippet, self.content, f"US2 필수 항목 누락: {snippet}")

    def test_us3_panic_escape_and_unit3_preview(self) -> None:
        # 4가지 패닉 탈출 시나리오와 대단원 3단계(브랜치 전략) 미리보기 표를 확인합니다.
        required_snippets = [
            "패닉 탈출",
            "fetch first",
            "<<<<<<<",
            "=======",
            ">>>>>>>",
            "git switch -c",
            "git reset --hard origin/main",
            "다음 대단원",
            "브랜치 전략",
            "GitHub Flow",
            "Git Flow",
            "git stash",
            "git rebase",
            "git cherry-pick",
        ]
        for snippet in required_snippets:
            self.assertIn(snippet, self.content, f"US3 필수 항목 누락: {snippet}")


if __name__ == "__main__":
    unittest.main()
