"""교안 마크다운 문서의 필수 섹션과 17단계 구성을 검증하는 테스트 모듈."""

from pathlib import Path
import re
import unittest

GUIDE_PATH = Path(__file__).resolve().parent.parent / "docs" / "git-practice-guide.md"
STEP_HEADING_RE = re.compile(r"^###\s+(\d+)단계\s*[:.]\s*.+$", re.MULTILINE)


class TestGuideBaseStructure(unittest.TestCase):
    """교안의 기본 구조와 단계 번호 연속성을 검증합니다."""

    def setUp(self) -> None:
        # 테스트마다 교안 원문을 읽어옵니다.
        self.assertTrue(GUIDE_PATH.exists(), f"교안 파일이 없습니다: {GUIDE_PATH}")
        self.content = GUIDE_PATH.read_text(encoding="utf-8")

    def test_has_title_and_prerequisites(self) -> None:
        # 문서 제목과 시작 전 준비사항(Git 2.23+ 및 POSIX 터미널 안내)이 있는지 확인합니다.
        self.assertIn("# ", self.content)
        self.assertIn("시작 전 준비사항", self.content)
        self.assertIn("2.23", self.content)

    def test_has_all_17_sequential_steps(self) -> None:
        # 1단계부터 17단계까지 빠짐없이 순서대로 존재하는지 확인합니다.
        found_numbers = [int(num) for num in STEP_HEADING_RE.findall(self.content)]
        self.assertEqual(
            found_numbers,
            list(range(1, 18)),
            f"1~17단계가 순서대로 구성되어야 합니다. 현재 검출된 단계: {found_numbers}",
        )

    def test_us1_steps_1_to_11_content(self) -> None:
        # 1~11단계의 핵심 명령, 용어 설명, 공용 PC 안내 및 체크포인트가 포함되었는지 확인합니다.
        required_snippets = [
            "git config --global --list",
            "git config --global user.name",
            "git config --global user.email",
            "--local",
            "mkdir git-practice",
            "git init",
            "01.txt",
            "git status",
            "git add 01.txt",
            'git commit -m "파일추가 : 01.txt"',
            "git diff",
            'git commit -m "수정 : 01.txt"',
            "git log --oneline",
            "git commit --amend",
            "확인 포인트",
        ]
        for snippet in required_snippets:
            self.assertIn(snippet, self.content, f"US1 필수 항목 누락: {snippet}")
        # 오타 명령어(git statu)가 실행 명령으로 안내되지 않았는지 확인합니다.
        self.assertNotRegex(self.content, r"(?m)^git statu\s*$")

    def test_us2_steps_12_to_14_and_troubleshooting(self) -> None:
        # 12~14단계 되돌리기 명령, --hard 경고 위치, 4가지 패닉 탈출 시나리오를 확인합니다.
        required_snippets = [
            "git reset --soft",
            "git reset --hard",
            "git restore --staged 01.txt",
            "git restore 01.txt",
            "패닉 탈출",
            ":q!",
            "git reflog",
            "detached HEAD",
            "git rm --cached",
        ]
        for snippet in required_snippets:
            self.assertIn(snippet, self.content, f"US2 필수 항목 누락: {snippet}")

        # 데이터 손실 경고가 git reset --hard 명령 블록보다 먼저 나오는지 확인합니다.
        warning_idx = self.content.find("복구 불가")
        hard_cmd_idx = self.content.find("git reset --hard <")
        self.assertNotEqual(warning_idx, -1, "--hard 데이터 손실 경고가 없습니다.")
        self.assertNotEqual(hard_cmd_idx, -1, "git reset --hard 명령 예시가 없습니다.")
        self.assertLess(warning_idx, hard_cmd_idx, "경고 문구가 --hard 명령보다 먼저 배치되어야 합니다.")

    def test_us3_steps_15_to_17_and_next_steps_preview(self) -> None:
        # 15~17단계(.gitignore, gitignore.io) 및 다음 단계 개념 미리보기 표를 확인합니다.
        required_snippets = [
            ".gitignore",
            "https://www.gitignore.io/",
            "다음 단계 미리보기",
            "branch",
            "switch",
            "merge",
            "stash",
            "rebase",
            "cherry-pick",
            "remote",
            "push",
            "pull",
        ]
        for snippet in required_snippets:
            self.assertIn(snippet, self.content, f"US3 필수 항목 누락: {snippet}")


if __name__ == "__main__":
    unittest.main()
