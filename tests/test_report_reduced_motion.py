from pathlib import Path

TEMPLATE = Path(__file__).parents[1] / "reports" / "template.html"


def test_reduced_motion_disables_report_animation_and_hover_movement():
    html = TEMPLATE.read_text()
    rule = html.split("@media (prefers-reduced-motion: reduce)", 1)[1].split("@media (max-width: 640px)", 1)[0]
    assert ".header-badge .dot { animation: none; }" in rule
    assert ".stat-card, .finding-card { transition: none; }" in rule
    assert "transform: none;" in rule
    assert "box-shadow: none;" in rule
    assert "outline" not in rule  # existing focus styles remain untouched
