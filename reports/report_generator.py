"""
report_generator.py — Vulnerability Report Generator
Produces JSON and styled HTML security reports from scan results.
"""

import json
import math
import os
import stat
import tempfile
from datetime import datetime
from jinja2 import Environment, FileSystemLoader


def format_duration(seconds: float) -> str:
    """Format a scan duration compactly without displaying rounded 60-second remainders."""
    value = max(0.0, float(seconds))
    rounded_seconds = math.floor(value + 0.5)
    if rounded_seconds < 60:
        return f"{value:.1f}s"
    if rounded_seconds < 3600:
        minutes, remainder = divmod(rounded_seconds, 60)
        return f"{minutes}m {remainder}s"
    hours, remainder = divmod(rounded_seconds, 3600)
    minutes = remainder // 60
    return f"{hours}h {minutes}m"


def _write_atomically(path: str, write) -> None:
    """Write one report file without exposing a partial replacement.

    Content goes to a unique temporary file in the destination directory,
    is flushed and closed, then replaces the destination. A reader sees
    either the previous complete file or the new complete file. On any
    failure the temporary file is removed, the original error propagates,
    and an existing destination (including its permissions) is unchanged.
    Concurrent writes use separate temporary files; the last successful
    replacement wins for that file. JSON and HTML are independent, so one
    can succeed while the other fails.
    """
    directory = os.path.dirname(os.path.abspath(path))
    fd, temp_path = tempfile.mkstemp(
        dir=directory, prefix=f".{os.path.basename(path)}.", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            write(f)
            f.flush()
            os.fsync(f.fileno())
        try:
            mode = stat.S_IMODE(os.stat(path).st_mode)
        except FileNotFoundError:
            mode = None
        if mode is not None:
            os.chmod(temp_path, mode)
        os.replace(temp_path, path)
    except BaseException:
        try:
            os.unlink(temp_path)
        except FileNotFoundError:
            pass
        raise


def generate_json_report(scan_results: dict, output_path: str) -> str:
    """
    Write scan results to a JSON file.

    Args:
        scan_results: The full results dict from the scanner.
        output_path: File path (without extension) to write to.

    Returns:
        Absolute path to the written file.
    """
    json_path = output_path + ".json"
    _write_atomically(
        json_path, lambda f: json.dump(scan_results, f, indent=2, default=str)
    )
    return json_path


def generate_html_report(scan_results: dict, output_path: str) -> str:
    """
    Render a rich, dashboard-style HTML report from scan results using Jinja2.

    Args:
        scan_results: The full results dict from the scanner.
        output_path: File path (without extension) to write to.

    Returns:
        Absolute path to the written file.
    """
    html_path = output_path + ".html"
    template_dir = os.path.dirname(os.path.abspath(__file__))
    env = Environment(loader=FileSystemLoader(template_dir), autoescape=True)
    env.filters["format_duration"] = format_duration
    template = env.get_template("template.html")

    all_findings = scan_results.get("findings", [])
    high = [f for f in all_findings if f.get("risk") == "High"]
    medium = [f for f in all_findings if f.get("risk") == "Medium"]
    low = [f for f in all_findings if f.get("risk") == "Low"]

    html_content = template.render(
        target=scan_results.get("target", "Unknown"),
        scan_time=scan_results.get("scan_time", ""),
        duration=scan_results.get("duration_seconds", 0),
        crawled_urls=scan_results.get("crawled_urls", []),
        forms_found=scan_results.get("forms_found", []),
        findings=all_findings,
        high=high,
        medium=medium,
        low=low,
        total=len(all_findings),
    )

    _write_atomically(html_path, lambda f: f.write(html_content))

    return html_path
