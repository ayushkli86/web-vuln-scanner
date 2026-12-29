from pathlib import Path

from jinja2 import Environment

TEMPLATE = Path(__file__).parents[1] / "reports" / "template.html"


def render(findings, urls):
    template = Environment(autoescape=True).from_string(TEMPLATE.read_text())
    return template.render(
        target="https://demo.invalid", scan_time="2026-01-01", duration=1,
        total=len(findings),
        high=[f for f in findings if f["risk"] == "High"],
        medium=[f for f in findings if f["risk"] == "Medium"],
        low=[f for f in findings if f["risk"] == "Low"],
        crawled_urls=urls, forms_found=[],
    )


def test_nonempty_summary_cards_link_to_stable_sections():
    html = render([
        {"risk": "High", "type": "A", "reason": "A"},
        {"risk": "Low", "type": "B", "reason": "B"},
    ], ["https://demo.invalid"])
    for anchor in ("high-risk", "low-risk", "discovered-endpoints"):
        assert f'href="#{anchor}"' in html
        assert f'id="{anchor}"' in html
    assert 'href="#medium-risk"' not in html


def test_zero_count_cards_are_not_dead_links():
    html = render([], [])
    assert 'href="#high-risk"' not in html
    assert 'href="#medium-risk"' not in html
    assert 'href="#low-risk"' not in html
    assert 'href="#discovered-endpoints"' not in html


def test_summary_links_have_visible_keyboard_focus_style():
    html = TEMPLATE.read_text()
    assert "a.stat-card:focus-visible" in html
    assert "outline: 3px solid" in html
