"""Keep the report's zero-finding copy within what the scan actually records."""

from pathlib import Path
from typing import Optional

from jinja2 import Template


ROOT = Path(__file__).resolve().parents[1]


def render_report(*, total: int, crawled_urls: list[str], high: Optional[list[dict]] = None) -> str:
    template = Template((ROOT / "reports" / "template.html").read_text(encoding="utf-8"))
    return template.render(
        target="demo.invalid",
        scan_time="2026-12-29",
        duration=0.0,
        forms_found=[],
        total=total,
        high=high or [],
        medium=[],
        low=[],
        crawled_urls=crawled_urls,
    )


def test_zero_findings_without_endpoints_does_not_claim_scan_success():
    html = render_report(total=0, crawled_urls=[])

    assert "No findings were recorded in this report." in html
    assert "No endpoints were crawled." in html
    assert "No vulnerabilities detected" not in html
    assert "passed all checks" not in html


def test_zero_findings_with_endpoints_reports_recorded_endpoint_count():
    html = render_report(
        total=0,
        crawled_urls=["https://demo.invalid/", "https://demo.invalid/about"],
    )

    assert "No findings were recorded." in html
    assert "The report includes 2 discovered endpoints." in html
    assert "No endpoints were crawled." not in html
    assert "passed all checks" not in html


def test_one_finding_does_not_show_zero_findings_message():
    html = render_report(
        total=1,
        crawled_urls=["https://demo.invalid/"],
        high=[{"type": "Example finding", "reason": "Synthetic test data"}],
    )

    assert "Example finding" in html
    assert "No findings were recorded" not in html
