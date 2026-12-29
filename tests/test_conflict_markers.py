import subprocess
from pathlib import Path

ROOT = Path(__file__).parents[1]


def find_conflict_blocks(text):
    lines = text.splitlines()
    findings = []
    index = 0
    while index < len(lines):
        if lines[index].startswith("<<<<<<< "):
            start = index + 1
            separator = next((i for i in range(index + 1, len(lines)) if lines[i] == "======="), None)
            if separator is not None:
                end = next((i for i in range(separator + 1, len(lines)) if lines[i].startswith(">>>>>>> ")), None)
                if end is not None:
                    findings.append((start, end + 1))
                    index = end
        index += 1
    return findings


def test_conflict_marker_detector_requires_a_complete_block():
    assert find_conflict_blocks("<<<<<<< ours\na\n=======\nb\n>>>>>>> theirs\n") == [(1, 5)]
    assert find_conflict_blocks("Heading\n=======\nordinary underline\n") == []
    assert find_conflict_blocks("<<<<<<< incomplete\ntext\n") == []


def test_tracked_markdown_and_report_template_have_no_conflict_blocks():
    result = subprocess.run(
        ["git", "ls-files", "*.md", "reports/template.html"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    paths = [ROOT / line for line in result.stdout.splitlines() if line]
    failures = []
    for path in paths:
        for start, end in find_conflict_blocks(path.read_text(encoding="utf-8")):
            failures.append(f"{path.relative_to(ROOT)}:{start}-{end}")
    assert not failures, "Unresolved Git conflict markers:\n" + "\n".join(failures)
