"""Keep the checked-in report examples synthetic and internally consistent."""

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples" / "reports"


def test_synthetic_report_examples_match_their_documented_counts():
    for name, expected in {
        "empty.json": {"total": 0, "high": 0, "medium": 0, "low": 0},
        "mixed.json": {"total": 3, "high": 1, "medium": 1, "low": 1},
    }.items():
        report = json.loads((EXAMPLES / name).read_text(encoding="utf-8"))
        assert report["summary"] == expected
        assert report["summary"]["total"] == len(report["findings"])
        assert all(url.startswith("https://") and url.split("/")[2].endswith(".invalid") for url in report["crawled_urls"])
        assert report["target"].split("/")[2].endswith(".invalid")


def test_mixed_example_covers_requested_optional_and_long_text_cases():
    report = json.loads((EXAMPLES / "mixed.json").read_text(encoding="utf-8"))
    assert max(map(len, report["crawled_urls"])) > 140
    assert any("&" in finding["type"] for finding in report["findings"])
    assert any("recommendation" not in finding for finding in report["findings"])
