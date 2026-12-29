from pathlib import Path

TEMPLATE = Path(__file__).parents[1] / "reports" / "template.html"


def test_saved_report_does_not_request_remote_fonts():
    html = TEMPLATE.read_text()
    assert "fonts.googleapis.com" not in html
    assert "fonts.gstatic.com" not in html
    assert "font-family: Inter, system-ui" in html
    assert "'SFMono-Regular', Consolas" in html
