"""Keep the report's zero-finding copy within what the scan actually records."""

from pathlib import Path
from typing import Optional

from reports.report_generator import generate_html_report


def render_report(tmp_path: Path, *, crawled_urls: list[str], findings: Optional[list[dict]] = None) -> str:
    result = {
        "target": "demo.invalid",
        "crawled_urls": crawled_urls,
        "findings": findings or [],
    }
    path = generate_html_report(result, str(tmp_path / "report"))
    return Path(path).read_text(encoding="utf-8")


def test_zero_findings_without_endpoints_does_not_claim_scan_success(tmp_path):
    html = render_report(tmp_path, crawled_urls=[])

    assert "No findings were recorded in this report." in html
    assert "No endpoints were crawled." in html
    assert "No vulnerabilities detected" not in html
    assert "passed all checks" not in html


def test_zero_findings_with_endpoints_reports_recorded_endpoint_count(tmp_path):
    html = render_report(
        tmp_path,
        crawled_urls=["https://demo.invalid/", "https://demo.invalid/about"],
    )

    assert "No findings were recorded." in html
    assert "The report includes 2 discovered endpoints." in html
    assert "No endpoints were crawled." not in html
    assert "passed all checks" not in html


def test_one_finding_does_not_show_zero_findings_message(tmp_path):
    html = render_report(
        tmp_path,
        crawled_urls=["https://demo.invalid/"],
        findings=[{"risk": "High", "type": "Example finding", "reason": "Synthetic test data"}],
    )

    assert "Example finding" in html
    assert "No findings were recorded" not in html
