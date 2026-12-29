from pathlib import Path

from jinja2 import Environment

TEMPLATE = Path(__file__).parents[1] / "reports" / "template.html"


def test_document_title_omits_target_but_report_body_retains_it():
    target = "https://demo.invalid/account?token=fictional-secret"
    template = Environment(autoescape=True).from_string(TEMPLATE.read_text())
    html = template.render(
        target=target,
        scan_time="2026-01-01 00:00:00",
        duration=1.0,
        total=0,
        high=[],
        medium=[],
        low=[],
        crawled_urls=[],
        forms_found=[],
    )
    title = html.split("<title>", 1)[1].split("</title>", 1)[0]
    assert title == "Web Vulnerability Scan Report"
    assert target not in title
    assert target in html
