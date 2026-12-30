# Synthetic report examples

These files contain fictional, non-executable data for previewing the saved HTML report. Every target and endpoint uses the reserved `.invalid` domain; none refers to a real service.

| File | Expected total | High | Medium | Low | Visible report sections |
| --- | ---: | ---: | ---: | ---: | --- |
| `empty.json` | 0 | 0 | 0 | 0 | Summary statistics, zero-findings state, and empty discovered-endpoints state |
| `mixed.json` | 3 | 1 | 1 | 1 | Summary statistics, High/Medium/Low findings, and discovered endpoints |

`mixed.json` intentionally includes a long URL, a finding without an optional recommendation, and a `Cookies & Session Settings` label so wrapping and text handling can be reviewed. The sample payload is inert placeholder text, not an instruction to run a test.

Use only these reviewed examples for public screenshots. Do not add real scan output, target details, credentials, cookies, or other private data. Generated report JSON and HTML remain ignored by Git; the exact example-file exceptions are tracked separately in issue #23.
