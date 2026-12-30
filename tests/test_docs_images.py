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


def png_dimensions(path: Path) -> tuple[int, int]:
    """Read dimensions from a PNG IHDR without decoding the image pixels."""
    header = path.read_bytes()[:24]
    if (
        len(header) != 24
        or header[:8] != b"\x89PNG\r\n\x1a\n"
        or header[12:16] != b"IHDR"
    ):
        raise ValueError(f"{path}: not a valid PNG IHDR")
    return int.from_bytes(header[16:20], "big"), int.from_bytes(header[20:24], "big")


def screenshot_width_errors(root: Path, expected_widths: dict[str, int]) -> list[str]:
    """Check committed screenshot dimensions only, not live browser layout."""
    errors = []
    for name, expected in expected_widths.items():
        path = root / "docs" / "screenshots" / name
        actual, _ = png_dimensions(path)
        if actual != expected:
            errors.append(f"{path}: expected width {expected}px, got {actual}px")
    return errors


def write_png_header(path: Path, width: int, height: int = 1) -> None:
    """Write a minimal synthetic PNG header for an offline dimension test."""
    path.write_bytes(
        b"\x89PNG\r\n\x1a\n"
        + (13).to_bytes(4, "big")
        + b"IHDR"
        + width.to_bytes(4, "big")
        + height.to_bytes(4, "big")
    )


def test_report_after_screenshots_match_advertised_widths():
    errors = screenshot_width_errors(
        ROOT,
        {
            "report-after-mobile-320.png": 320,
            "report-after-desktop-1280.png": 1280,
        },
    )
    assert errors == [], "\n".join(errors)


def test_screenshot_width_mismatch_reports_file_expected_and_actual(tmp_path):
    path = tmp_path / "docs" / "screenshots" / "report-after-mobile-320.png"
    path.parent.mkdir(parents=True)
    write_png_header(path, width=321)

    errors = screenshot_width_errors(
        tmp_path,
        {"report-after-mobile-320.png": 320},
    )

    assert len(errors) == 1
    assert "report-after-mobile-320.png" in errors[0]
    assert "expected width 320px" in errors[0]
    assert "got 321px" in errors[0]
