# Previewing the HTML Report Dashboard

You can view an existing HTML report or preview dashboard template changes locally without scanning a website.

## 1. View an existing HTML report

No Python installation or project dependencies are required.

1. Locate an existing generated `.html` report.
2. Open it directly in Chrome, Firefox, or Edge.
3. The browser displays the saved report.

This workflow does not require the scanner, a running server, or a live target.

## 2. Preview template changes

To render an edited template locally, you need:

- Python 3.
- Jinja2 3.1.0 or later.
- A modern web browser.

The template and generator are located here:

```text
reports/
├── report_generator.py
└── template.html
```

The generator loads `template.html` from its own directory. Keep both files together.

From the repository root, install the only required third-party dependency:

```bash
python -m pip install "Jinja2>=3.1.0"
```

You do not need Flask or the scanner's other dependencies for this preview.

## 3. Generate a fictional preview

Keep fictional preview examples and generated previews under:

```text
docs/examples/
```

From the repository root, start Python:

```bash
python
```

Paste this example:

```python
from pathlib import Path
from reports.report_generator import generate_html_report

output_dir = Path("docs/examples")
output_dir.mkdir(parents=True, exist_ok=True)

sample_results = {
    "target": "https://demo.invalid",
    "scan_time": "2026-12-29 10:00:00",
    "duration_seconds": 1.5,
    "crawled_urls": [
        "https://demo.invalid/"
    ],
    "forms_found": [],
    "findings": [
        {
            "type": "Example Security Header",
            "risk": "Medium",
            "url": "https://demo.invalid/",
            "reason": "A fictional example finding.",
            "recommendation": "Configure the appropriate security header."
        }
    ]
}

report_path = generate_html_report(
    sample_results,
    str(output_dir / "preview")
)

print(f"Preview generated: {report_path}")
```

The expected output is:

```text
docs/examples/preview.html
```

Open `preview.html` in your browser.

No scan or HTTP request to the fictional target is performed.

## 4. Successful preview

The rendered dashboard should show:

- Web Vulnerability Report heading.
- Target: `https://demo.invalid`.
- One total issue.
- Zero high-risk findings.
- One medium-risk finding.
- Zero low-risk findings.
- One crawled URL.
- The fictional finding and its recommendation.

You should see rendered values rather than raw Jinja2 expressions such as `{{ target }}` or `{% for f in high %}`.

**Offline fonts:** The template references Google Fonts. For a strictly offline preview, temporarily comment out its two external font link elements in `reports/template.html` before generating the report. The existing system-font fallback will still display the dashboard. Restore the original links after testing if you do not intend to change them.

## 5. Troubleshooting

### Missing Jinja2 dependency

If you see:

```text
ModuleNotFoundError: No module named 'jinja2'
```

Install Jinja2 using the same Python interpreter that runs the preview:

```bash
python -m pip install "Jinja2>=3.1.0"
```

### Raw template displayed in the browser

If you see `{{ target }}` or `{% if high %}` in the browser, you opened `reports/template.html` directly.

This file is a Jinja2 template, not a rendered report.

Run the preview example and open:

```text
docs/examples/preview.html
```

### Preview file not found

Check that the preview script completed successfully and that `docs/examples/` exists.

## 6. Verification record

Record the actual results after testing:

| Item             | Result                                                  |
| ---------------- | ------------------------------------------------------- |
| Operating system | [OS and version]                                        |
| Browser          | [Browser and version]                                   |
| Test data        | Fictional demo.invalid                                  |
| Preview result   | [Pass/Fail]                                             |
| Network access   | No live target or scan; external font requests disabled |

No real targets, scan results, credentials, or private information are needed.
