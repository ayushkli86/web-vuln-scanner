"""Keep essential report content visible in forced-colors environments."""

from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]


def test_forced_colors_override_preserves_heading_cards_badges_and_links():
    template = (ROOT / "reports" / "template.html").read_text(encoding="utf-8")
    match = re.search(
        r"@media\s*\(forced-colors:\s*active\)\s*\{(?P<rules>.*?)\n    \}",
        template,
        flags=re.DOTALL,
    )

    assert match is not None
    rules = match.group("rules")
    assert "-webkit-text-fill-color: CanvasText" in rules
    assert "background: none" in rules
    assert "border: 1px solid CanvasText" in rules
    assert "border: 1px solid ButtonText" in rules
    assert "color: LinkText" in rules
    assert "outline: 2px solid Highlight" in rules
