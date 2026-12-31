from reports.report_generator import generate_html_report


def test_populated_sections_link_back_to_summary(tmp_path):
    output = generate_html_report(
        {
            "target": "example.invalid",
            "duration_seconds": 1,
            "crawled_urls": ["https://example.invalid/a", "https://example.invalid/b"],
            "forms_found": [],
            "findings": [
                {"risk": "High", "type": "High example", "reason": "High reason"},
                {"risk": "Medium", "type": "Medium example", "reason": "Medium reason"},
                {"risk": "Low", "type": "Low example", "reason": "Low reason"},
            ],
        },
        str(tmp_path / "populated-report"),
    )

    html = open(output, encoding="utf-8").read()
    assert html.count('id="summary"') == 1
    assert html.count('href="#summary"') == 4
    assert html.count('class="back-to-summary"') == 4
    assert html.count("Back to summary") == 4


def test_empty_sections_do_not_get_return_links(tmp_path):
    output = generate_html_report(
        {
            "target": "example.invalid",
            "duration_seconds": 0,
            "crawled_urls": [],
            "forms_found": [],
            "findings": [],
        },
        str(tmp_path / "empty-report"),
    )

    html = open(output, encoding="utf-8").read()
    assert html.count('id="summary"') == 1
    assert 'href="#summary"' not in html
