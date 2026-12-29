from pathlib import Path

TEMPLATE = Path(__file__).parents[1] / "reports" / "template.html"


def test_forced_colors_uses_system_colors_and_keeps_links_recognizable():
    html = TEMPLATE.read_text()
    rule = html.split("@media (forced-colors: active)", 1)[1].split("@media (max-width: 640px)", 1)[0]
    assert ".header-title" in rule
    assert "-webkit-text-fill-color: CanvasText" in rule
    assert "background: Canvas" in rule
    assert "border: 1px solid CanvasText" in rule
    assert "color: LinkText" in rule
    assert "text-decoration: underline" in rule
