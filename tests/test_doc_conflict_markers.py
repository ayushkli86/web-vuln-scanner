"""Keep unresolved Git conflict blocks out of published documentation."""

from pathlib import Path
import re
import subprocess


ROOT = Path(__file__).resolve().parents[1]
OPEN_MARKER = re.compile(r"^<{7,}\s+\S")
BASE_MARKER = re.compile(r"^\|{7,}(?:\s+\S.*)?$")
SEPARATOR = re.compile(r"^={7,}\s*$")
CLOSE_MARKER = re.compile(r"^>{7,}\s+\S")


def tracked_document_paths(root: Path) -> list[Path]:
    result = subprocess.run(
        ["git", "ls-files", "-z", "--", "*.md", "reports/template.html"],
        cwd=root,
        check=True,
        capture_output=True,
    )
    return [root / name for name in result.stdout.decode().split("\0") if name]


def conflict_marker_lines(text: str) -> list[int]:
    """Return lines belonging to an unresolved conflict block."""
    found = []
    in_conflict = False
    for line_number, line in enumerate(text.splitlines(), start=1):
        if OPEN_MARKER.match(line):
            in_conflict = True
            found.append(line_number)
        elif CLOSE_MARKER.match(line):
            found.append(line_number)
            in_conflict = False
        elif in_conflict and (BASE_MARKER.match(line) or SEPARATOR.match(line)):
            found.append(line_number)
    return found


def test_tracked_documentation_has_no_conflict_markers():
    for path in tracked_document_paths(ROOT):
        with path.open(encoding="utf-8") as document:
            lines = conflict_marker_lines(document.read())
        assert not lines, f"{path.relative_to(ROOT)}:{lines[0]}: unresolved Git conflict marker"


def test_reports_conflict_block_lines_but_not_markdown_underlines():
    markdown = (
        "Heading\n=======\n\n"
        "<<<<<<< HEAD\ncurrent text\n=======\nincoming text\n>>>>>>> feature-branch\n"
    )
    assert conflict_marker_lines(markdown) == [4, 6, 8]


def test_reports_an_unclosed_conflict_start():
    assert conflict_marker_lines("text\n<<<<<<< HEAD\nunfinished") == [2]


def test_only_tracked_markdown_and_report_template_are_selected():
    paths = {path.relative_to(ROOT).as_posix() for path in tracked_document_paths(ROOT)}
    assert "reports/template.html" in paths
    assert "README.md" in paths
    assert all(path.endswith(".md") or path == "reports/template.html" for path in paths)
