from types import SimpleNamespace

from modules import header_checker


def test_check_headers_reports_missing_security_headers(monkeypatch):
    monkeypatch.setattr(
        header_checker.requests,
        "get",
        lambda *args, **kwargs: SimpleNamespace(headers={}),
    )

    findings = header_checker.check_headers("https://example.com")

    missing_headers = {
        finding["header"]
        for finding in findings
        if finding["type"] == "Missing Security Header"
    }
    assert missing_headers == set(header_checker.SECURITY_HEADERS)


def test_check_headers_reports_misconfigured_values(monkeypatch):
    headers = {
        "X-Frame-Options": "ALLOWALL",
        "X-XSS-Protection": "0",
    }
    monkeypatch.setattr(
        header_checker.requests,
        "get",
        lambda *args, **kwargs: SimpleNamespace(headers=headers),
    )

    findings = header_checker.check_headers("https://example.com")

    misconfigured_headers = {
        finding["header"]
        for finding in findings
        if finding["type"] == "Misconfigured Security Header"
    }
    assert misconfigured_headers == set(headers)
