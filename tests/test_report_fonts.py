"""Saved reports should not need a third-party font request to render."""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_saved_report_uses_local_system_font_stacks_only():
    template = (ROOT / "reports" / "template.html").read_text(encoding="utf-8")

    assert "fonts.googleapis.com" not in template
    assert "fonts.gstatic.com" not in template
    assert "@import url(" not in template
    assert "font-family: system-ui" in template
    assert "font-family: ui-monospace" in template
