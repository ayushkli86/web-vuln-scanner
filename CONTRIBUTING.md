# Contributing to Web Vulnerability Scanner

You can help by improving the report dashboard, writing documentation, translating guides or testing how reports display. You can do all of this offline with fictional data.

New to GitHub? [Walk through your first documentation pull request](docs/first-contribution.md) in the web editor.

## Choose a task

- Browse [good first issues](https://github.com/moviii/web-vuln-scanner/labels/good%20first%20issue) for a small, well-defined change or [help wanted](https://github.com/moviii/web-vuln-scanner/labels/help%20wanted) for the full list of tasks seeking contributors.
- Check the discussion and linked pull requests for work in progress. If you want to take a task, leave a comment describing your approach. Ask about unclear requirements before starting a large change.
- For a new idea, describe who it helps, what they struggle with and how you would verify the improvement. Include a synthetic example if useful.

## Prepare a pull request

1. Fork the repository and create a short branch from the latest `main`, such as `docs/report-glossary`. For a small Markdown edit you can use GitHub's web editor.
2. Keep the change focused on one problem. Use the checks below and the acceptance criteria in the issue.
3. Open a pull request against `moviii/web-vuln-scanner:main`. Explain what changed, how you checked it and any limitations. Link the issue with `Closes #123` if the pull request fully resolves it.
4. Respond to review comments and push revisions to the same branch. If a check fails, share the relevant error with private details removed.

## Check your work

For instructions on previewing the HTML report, see the [report dashboard preview guide](docs/report-dashboard-preview.md).

| Change        | What to include in the pull request                                                                                                        |
| ------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| Documentation | Preview the Markdown, follow the links and check headings and paths.                                                                       |
| Report design | Use fictional data. Include before and after screenshots at a narrow phone width and a desktop width. Check long text and the empty state. |
| Accessibility | Describe keyboard navigation, visible focus, zoom and how information reads without color.                                                 |
| Report tests  | Describe the cases covered, the local test command you ran and the result. Keep tests offline and deterministic.                           |
| Translation   | Link the source version, retain file paths and placeholders and mention any terminology that needs a second reader.                        |

## Protect private information

Use invented examples such as `demo.invalid`. Keep real reports, target details, credentials, cookies and personal information out of commits, screenshots and public discussions. Only test systems you own or have explicit permission to test. If you find a sensitive security issue, contact the maintainer privately before disclosing details.

## Community and licensing

Give specific, respectful feedback. Explain the user impact of a requested change and help new contributors understand the next step. Submit only work you have the right to share under the project's [MIT license](LICENSE).

## Troubleshoot GitHub Actions checks

The repository's **Python package** workflow runs the `build` job. Open the pull request's **Checks** tab, select **Python package / build**, and expand the step marked with a red failure icon to read the relevant error. The matrix runs the checks on the configured Python versions, so compare the failing matrix entry as well as the step name.

Common red or pending states mean different things:

- **Awaiting approval:** GitHub is waiting for a maintainer to approve a workflow run, often for a first-time contributor. This is not a test failure. Wait for the repository maintainers; do not try to bypass the approval gate.
- **Setup failure:** The job failed while checking out code, selecting Python or installing dependencies. Read the first failing setup step and check whether the workflow or dependency configuration changed. A test has not necessarily run yet.
- **Lint or test failure:** The workflow reached `Lint with flake8` or `Test with pytest` and reported a code or assertion failure. Reproduce the relevant command locally, fix the underlying issue and push an update. Do not disable or weaken the check to make it green.

A useful sanitized report looks like this:

```text
Workflow: Python package
Job: build (Python 3.11)
Step: Test with pytest
Result: 1 failed, 24 passed
Failure: test_report_empty_state.py::test_empty_crawl
Summary: expected the empty-crawl message; received the populated-endpoints message.
```

Remove private paths, usernames, tokens, target URLs and customer data before sharing logs. Include the workflow, job, step and concise failure reason rather than pasting an entire runner log.
