"""Check ordinary inline Markdown image paths in tracked README/docs files.

Reference-style images and raw HTML/MDX image elements are intentionally out
of scope; this check does not fetch remote URLs or execute Markdown examples.
"""

from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
INLINE_IMAGE = re.compile(r"!\[[^\]]*\]\((<[^>]+>|[^\s)]+)(?:\s+[^)]*)?\)")


def missing_local_images(markdown: str, source: Path) -> list[str]:
    """Return missing ordinary inline image targets relative to source."""
    errors = []
    in_fence = False
    fence_char = ""
    fence_length = 0

    for line_number, line in enumerate(markdown.splitlines(), start=1):
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if marker:
            current, remainder = marker.groups()
            if not in_fence:
                in_fence = True
                fence_char = current[0]
                fence_length = len(current)
            elif (
                current[0] == fence_char
                and len(current) >= fence_length
                and not remainder.strip()
            ):
                in_fence = False
            continue
        if in_fence:
            continue

        for match in INLINE_IMAGE.finditer(line):
            target = match.group(1).strip("<>")
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            destination = (source.parent / unquote(parsed.path)).resolve()
            if not destination.is_file():
                errors.append(
                    f"{source}:{line_number}: missing local image {parsed.path}"
                )
    return errors


def tracked_markdown_files(root: Path) -> list[Path]:
    result = subprocess.run(
        ["git", "ls-files", "-z", "--", "README.md", "docs/"],
        cwd=root,
        check=True,
        capture_output=True,
    )
    return [
        root / name
        for name in result.stdout.decode().split("\0")
        if name.endswith(".md")
    ]


def test_tracked_readme_and_docs_images_exist():
    for source in tracked_markdown_files(ROOT):
        errors = missing_local_images(source.read_text(encoding="utf-8"), source)
        assert not errors, "\n".join(errors)


def test_valid_nested_relative_image_uses_source_directory(tmp_path):
    docs = tmp_path / "docs" / "guides"
    images = tmp_path / "docs" / "images"
    docs.mkdir(parents=True)
    images.mkdir(parents=True)
    (images / "diagram.png").write_bytes(b"fictional image fixture")
    source = docs / "guide.md"

    errors = missing_local_images("![diagram](../images/diagram.png)", source)
    assert errors == []


def test_missing_image_reports_source_and_target(tmp_path):
    source = tmp_path / "docs" / "guide.md"
    errors = missing_local_images("Intro\n\n![missing](../images/missing.png)", source)

    assert len(errors) == 1
    assert "docs/guide.md:3" in errors[0]
    assert "../images/missing.png" in errors[0]


def test_remote_images_do_not_trigger_network_access_and_fences_are_ignored():
    markdown = (
        "![remote](https://example.invalid/image.png)\n\n"
        "```md\n![example](missing-in-code.png)\n```\n"
        "````md\n```md\n![nested](missing-nested.png)\n```\n````\n"
        "[reference image]: missing-reference.png\n"
        "<img src=\"missing-html-image.png\">\n"
    )
    assert missing_local_images(markdown, Path("docs/guide.md")) == []
