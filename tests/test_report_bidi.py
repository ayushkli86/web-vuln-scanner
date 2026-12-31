"""User-provided report text should not reorder adjacent English labels."""

from pathlib import Path
import re

from reports.report_generator import generate_html_report


def render_finding(tmp_path: Path, *, finding_type: str, reason: str, recommendation: str) -> str:
    url = "https://demo.invalid/path?q=1"
    result = {
        "target": "demo.invalid",
        "crawled_urls": [url],
        "findings": [{
            "risk": "High",
            "type": finding_type,
            "reason": reason,
            "recommendation": recommendation,
            "url": url,
        }],
    }
    path = generate_html_report(result, str(tmp_path / "report"))
    return Path(path).read_text(encoding="utf-8")


def test_mixed_rtl_finding_fields_are_isolated_and_urls_stay_ltr(tmp_path):
    finding_type = "اختبار (API) 123"
    reason = "تم فحص الرابط (version 2) — 123"
    recommendation = "راجع الإعدادات (TLS) ثم أعد الاختبار"
    html = render_finding(
        tmp_path,
        finding_type=finding_type,
        reason=reason,
        recommendation=recommendation,
    )

    for value in (finding_type, reason, recommendation):
        assert f'<bdi dir="auto">{value}</bdi>' in html
    assert '<a href="https://demo.invalid/path?q=1" target="_blank" dir="ltr">' in html
    assert "Recommendation:" in html


def test_english_finding_fields_keep_their_text_inside_auto_direction_isolates(tmp_path):
    html = render_finding(
        tmp_path,
        finding_type="Missing security header",
        reason="The fictional response omitted this header.",
        recommendation="Add the header to the example response.",
    )

    values = re.findall(r'<bdi dir="auto">(.*?)</bdi>', html)
    assert "Missing security header" in values
    assert "The fictional response omitted this header." in values
    assert "Add the header to the example response." in values
