"""GitHub Flavored Markdown(GFM) 렌더링 규칙을 검증하는 테스트 모듈."""

from pathlib import Path
import re
import unittest

DOCS_DIR = Path(__file__).resolve().parent.parent / "docs"

# 목록 항목 시작 패턴 (예: "- ", "* ", "1. ")
LIST_ITEM_RE = re.compile(r"^(\s*)(?:[-*+]|\d+\.)\s+")
# 펜스 코드 블록 시작/종료 패턴 (``` 또는 ~~~)
FENCE_RE = re.compile(r"^(\s*)(`{3,}|~{3,})(.*)$")
# 별표 3개 이상 연속 패턴 (중첩 강조/잘못된 강조 금지)
TRIPLE_ASTERISK_RE = re.compile(r"\*{3,}")
# 닫는 ** 앞에 구두점이 오고 바로 뒤에 한국어 음절 또는 영숫자 문자가 이어지는 패턴
# CommonMark 규칙상 볼드 렌더링이 깨지는 대표 사례를 검출합니다.
BROKEN_BOLD_RE = re.compile(r'[^\s*][)"\'`.%!?]\*\*[가-힣A-Za-z0-9]')


def find_gfm_violations(markdown_text: str) -> list[str]:
    """마크다운 본문에서 헌법 원칙 V의 GFM 렌더링 위반 항목을 찾아 반환합니다."""
    violations: list[str] = []
    lines = markdown_text.splitlines()

    in_fence = False
    fence_char = ""
    fence_len = 0
    expected_list_indent: int | None = None
    active_list_indent: int | None = None

    for line_no, line in enumerate(lines, start=1):
        fence_match = FENCE_RE.match(line)

        if in_fence:
            # 닫는 펜스인지 확인합니다.
            if (
                fence_match
                and fence_match.group(2)[0] == fence_char
                and len(fence_match.group(2)) >= fence_len
                and fence_match.group(3).strip() == ""
            ):
                if expected_list_indent is not None and len(fence_match.group(1)) < expected_list_indent:
                    violations.append(
                        f"L{line_no}: 목록 내부 닫는 코드 펜스의 들여쓰기가 부족합니다."
                    )
                in_fence = False
                expected_list_indent = None
                continue

            # 목록 내부 코드 블록의 본문 줄은 빈 줄이 아닌 한 목록 연속 들여쓰기를 유지해야 합니다.
            if expected_list_indent is not None and line.strip() != "":
                leading_spaces = len(line) - len(line.lstrip(" "))
                if leading_spaces < expected_list_indent:
                    violations.append(
                        f"L{line_no}: 목록 내부 코드 블록 줄의 들여쓰기가 부족합니다 ({leading_spaces} < {expected_list_indent})."
                    )
            continue

        # 코드 블록 밖에서만 강조/볼드 문법을 검사합니다.
        if TRIPLE_ASTERISK_RE.search(line):
            violations.append(f"L{line_no}: 별표 3개 이상 연속('***') 사용이 금지되어 있습니다.")

        if BROKEN_BOLD_RE.search(line):
            violations.append(
                f"L{line_no}: 구두점 뒤 닫는 '**'에 조사/문자가 바로 붙어 CommonMark 볼드가 깨집니다."
            )

        if fence_match:
            in_fence = True
            fence_char = fence_match.group(2)[0]
            fence_len = len(fence_match.group(2))
            fence_indent = len(fence_match.group(1))
            # 목록 직후에 여는 펜스가 0칸이면 최상위 배치로 허용하고, 1칸 이상이면 목록 들여쓰기를 요구합니다.
            if active_list_indent is not None and fence_indent > 0:
                expected_list_indent = active_list_indent
                if fence_indent < expected_list_indent:
                    violations.append(
                        f"L{line_no}: 목록 내부 여는 코드 펜스의 들여쓰기가 부족합니다."
                    )
            else:
                expected_list_indent = None
            continue

        # 현재 줄이 목록 항목인지 추적합니다.
        list_match = LIST_ITEM_RE.match(line)
        if list_match:
            # 목록 기호와 공백을 합친 최소 연속 들여쓰기 폭을 기록합니다.
            active_list_indent = len(list_match.group(0))
        elif line.strip() == "":
            pass
        elif not line.startswith(" "):
            active_list_indent = None

    if in_fence:
        violations.append("문서 끝에 닫히지 않은 코드 펜스가 남아 있습니다.")

    return violations


class TestMarkdownGfmCompliance(unittest.TestCase):
    """교안 마크다운 문서의 GFM/CommonMark 렌더링 안전성을 검증합니다."""

    def test_all_learner_guides_have_no_gfm_violations(self) -> None:
        # docs/ 아래 모든 학습자용 마크다운 교안이 GFM 렌더링 규칙을 준수하는지 확인합니다.
        md_files = sorted(DOCS_DIR.glob("*.md"))
        self.assertGreaterEqual(len(md_files), 1, f"교안 파일이 없습니다: {DOCS_DIR}")
        for md_path in md_files:
            with self.subTest(guide=md_path.name):
                content = md_path.read_text(encoding="utf-8")
                violations = find_gfm_violations(content)
                self.assertEqual(
                    violations,
                    [],
                    f"{md_path.name} GFM 위반 발견:\n" + "\n".join(violations),
                )


if __name__ == "__main__":
    unittest.main()
