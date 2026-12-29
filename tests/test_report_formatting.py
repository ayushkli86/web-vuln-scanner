from pathlib import Path

from jinja2 import Environment

TEMPLATE = Path(__file__).parents[1] / "reports" / "template.html"


def render(findings):
    template = Environment(autoescape=True).from_string(TEMPLATE.read_text())
    return template.render(
        target="https://demo.invalid",
        scan_time="2026-01-01 00:00:00",
        duration=12.5,
        total=len(findings),
        high=[item for item in findings if item["risk"] == "High"],
        medium=[item for item in findings if item["risk"] == "Medium"],
        low=[item for item in findings if item["risk"] == "Low"],
        crawled_urls=["https://demo.invalid/"],
        forms_found=[],
    )


def test_mixed_report_displays_each_severity_count_and_finding():
    html = render([
        {"risk": "High", "type": "SQL injection", "reason": "High example"},
        {"risk": "Medium", "type": "Missing header", "reason": "Medium example"},
        {"risk": "Low", "type": "Information", "reason": "Low example"},
    ])
    assert 'class="stat-number">3</div>' in html
    assert 'class="stat-number">1</div>' in html
    assert "High example" in html
    assert "Medium example" in html
    assert "Low example" in html
    assert "High Risk Vulnerabilities" in html
    assert "Medium Risk Vulnerabilities" in html
    assert "Low Risk / Informational" in html


def test_empty_report_has_no_finding_groups_and_keeps_endpoint_section():
    html = render([])
    assert "High Risk Vulnerabilities" not in html
    assert "Medium Risk Vulnerabilities" not in html
    assert "Low Risk / Informational" not in html
    assert "Discovered Endpoints" in html


def test_missing_recommendation_is_optional_and_special_text_is_escaped():
    html = render([{
        "risk": "High",
        "type": "Input <script> & validation",
        "reason": "Text containing <tag> & ampersand",
    }])
    assert "Input &lt;script&gt; &amp; validation" in html
    assert "Text containing &lt;tag&gt; &amp; ampersand" in html
    assert "<script>" not in html
    assert "Recommendation:" not in html
