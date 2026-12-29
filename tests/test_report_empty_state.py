from pathlib import Path

from jinja2 import Environment

TEMPLATE = Path(__file__).parents[1] / "reports" / "template.html"


def render_report(crawled_urls):
    template = Environment(autoescape=True).from_string(TEMPLATE.read_text())
    return template.render(
        target="https://demo.invalid",
        scan_time="2026-01-01 00:00:00",
        duration=1.0,
        total=0,
        high=[],
        medium=[],
        low=[],
        crawled_urls=crawled_urls,
        forms_found=[],
    )


def test_empty_findings_with_no_crawled_endpoints_is_not_a_pass():
    html = render_report([])
    assert "No endpoints were crawled" in html
    assert "does not prove" not in html
    assert "passed all checks" not in html


def test_empty_findings_with_crawled_endpoints_describes_recorded_scope():
    html = render_report(["https://demo.invalid/", "https://demo.invalid/login"])
    assert "crawled 2 endpoint(s)" in html
    assert "does not prove that the target is free of vulnerabilities" in html
    assert "No endpoints were crawled" not in html
    assert "passed all checks" not in html


def test_zero_findings_copy_is_hidden_when_findings_exist():
    template = Environment(autoescape=True).from_string(TEMPLATE.read_text())
    html = template.render(
        target="https://demo.invalid",
        scan_time="2026-01-01 00:00:00",
        duration=1.0,
        total=1,
        high=[{"type": "Example", "reason": "Finding", "url": "https://demo.invalid"}],
        medium=[], low=[], crawled_urls=["https://demo.invalid"], forms_found=[],
    )
    assert "No findings were recorded" not in html
