# Sharing report examples safely

Use fictional data when asking for help with report layout, scanner behaviour or documentation. A public issue or pull request is not a safe place to publish a real scan report.

## Check text before sharing

- Replace real hostnames with reserved names such as `demo.invalid`.
- Remove URL paths, query parameters and fragments that identify accounts, internal routes or contain tokens.
- Remove cookies, authorization headers, session IDs, API keys, email addresses and personal information.
- Replace real file paths, usernames, customer names and organization names with fictional values.
- Check code blocks, terminal output, browser tabs and copied page titles—not only the visible finding summary.

For example, change a real-looking entry such as:

```text
https://portal.example.test/customer/4821?session=REDACTED
```

to a deliberately invented example:

```text
https://demo.invalid/account/example
```

The placeholder must not be a real customer hostname or a reachable internal service.

## Check screenshots and exported files

- Recreate the report with fictional findings instead of capturing a real customer report.
- Close unrelated browser tabs and hide bookmarks, account avatars and desktop notifications.
- Inspect the full image at its original size; cropping or blurring a visible region can leave other copies of the same detail elsewhere.
- Remove image metadata when it could reveal author, device, location or local file information.
- Reopen the final exported image or text file and inspect it again before attaching it.
- Search the final text for hostnames, email addresses, tokens, cookies, internal IPs and private file paths.

## Layout issue or sensitive disclosure?

A public layout issue describes a reproducible display problem using invented data. A suspected exposure of credentials, customer data, private endpoints or other sensitive information is a security issue: do not publish the evidence in an issue, discussion, screenshot or pull request. Follow the private reporting instructions in [SECURITY.md](../SECURITY.md) instead.

Only scan systems you own or have explicit permission to assess. Never attach a real report merely to demonstrate a styling problem.
