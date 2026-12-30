"""User-provided report text should not reorder adjacent English labels."""

from pathlib import Path
import re

from jinja2 import Template


ROOT = Path(__file__).resolve().parents[1]


def render_finding(*, finding_type: str, reason: str, recommendation: str) -> str:
    template = Template((ROOT / "reports" / "template.html").read_text(encoding="utf-8"))
    return template.render(
        target="demo.invalid",
        scan_time="2026-12-29",
        duration=1.0,
        forms_found=[],
        total=1,
        high=[
            {
                "type": finding_type,
                "reason": reason,
                "recommendation": recommendation,
                "url": "https://demo.invalid/path?q=1",
            }
        ],
        medium=[],
        low=[],
        crawled_urls=["https://demo.invalid/path?q=1"],
    )


def test_mixed_rtl_finding_fields_are_isolated_and_urls_stay_ltr():
    finding_type = "اختبار (API) 123"
    reason = "تم فحص الرابط (version 2) — 123"
    recommendation = "راجع الإعدادات (TLS) ثم أعد الاختبار"
    html = render_finding(
        finding_type=finding_type,
        reason=reason,
        recommendation=recommendation,
    )

    for value in (finding_type, reason, recommendation):
        assert f'<bdi dir="auto">{value}</bdi>' in html
    assert '<a href="https://demo.invalid/path?q=1" target="_blank" dir="ltr">' in html
    assert "Recommendation:" in html


def test_english_finding_fields_keep_their_text_inside_auto_direction_isolates():
    html = render_finding(
        finding_type="Missing security header",
        reason="The fictional response omitted this header.",
        recommendation="Add the header to the example response.",
    )

    values = re.findall(r'<bdi dir="auto">(.*?)</bdi>', html)
    assert "Missing security header" in values
    assert "The fictional response omitted this header." in values
    assert "Add the header to the example response." in values
