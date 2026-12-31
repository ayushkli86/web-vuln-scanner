"""Fault-injection tests for atomic JSON/HTML report writes (issue #73)."""
import json
import os
import stat

import pytest

from reports import report_generator
from reports.report_generator import generate_html_report, generate_json_report

RESULTS = {"target": "demo.invalid", "findings": []}


def leftovers(directory):
    return [name for name in os.listdir(directory) if name.endswith(".tmp")]


def test_fresh_json_write(tmp_path):
    path = generate_json_report(RESULTS, str(tmp_path / "report"))
    assert json.loads(open(path, encoding="utf-8").read())["target"] == "demo.invalid"
    assert leftovers(tmp_path) == []


def test_successful_overwrite_preserves_permissions(tmp_path):
    dest = tmp_path / "report.json"
    dest.write_text("old", encoding="utf-8")
    os.chmod(dest, 0o640)
    generate_json_report(RESULTS, str(tmp_path / "report"))
    assert stat.S_IMODE(os.stat(dest).st_mode) == 0o640
    assert "demo.invalid" in dest.read_text(encoding="utf-8")
    assert leftovers(tmp_path) == []


def test_partial_serialization_failure_keeps_old_report(tmp_path, monkeypatch):
    dest = tmp_path / "report.json"
    dest.write_bytes(b"previous report")
    os.chmod(dest, 0o600)

    def partial_dump(_data, f, **_kwargs):
        f.write('{"partial":')
        raise ValueError("boom")

    monkeypatch.setattr(report_generator.json, "dump", partial_dump)
    with pytest.raises(ValueError, match="boom"):
        generate_json_report(RESULTS, str(tmp_path / "report"))
    assert dest.read_bytes() == b"previous report"
    assert stat.S_IMODE(os.stat(dest).st_mode) == 0o600
    assert leftovers(tmp_path) == []


def test_failed_replacement_keeps_old_html_report(tmp_path, monkeypatch):
    dest = tmp_path / "report.html"
    dest.write_bytes(b"previous html")

    def fail_replace(_src, _dst):
        raise OSError("replace failed")

    monkeypatch.setattr(report_generator.os, "replace", fail_replace)
    with pytest.raises(OSError, match="replace failed"):
        generate_html_report(RESULTS, str(tmp_path / "report"))
    assert dest.read_bytes() == b"previous html"
    assert leftovers(tmp_path) == []
