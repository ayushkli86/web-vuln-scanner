# Your first documentation pull request

A pull request (PR) asks maintainers to review changes from your branch.
You can practice in a fork, your own copy of the repository, using just a browser.

## 1. Choose a change

**Fictional issue #12345:** A sample report says “Total: 3”. Does that mean
three pages or three findings? Suppose the example lists three findings on
one page. Change the caption to **Total findings: 3**. This clarifies the
documentation without changing the report generator.

For a real contribution, open **Issues**, find a documentation task, check
the discussion and linked PRs, then comment with your plan. Follow the
[contributor guide](../CONTRIBUTING.md). For practice, skip the comment
and use a sample paragraph in your own fork. Don't post the fictional issue.

## 2. Edit and preview

1. Open the relevant Markdown file on the project's latest `main`. Select
   the pencil (**Edit this file**). Choose **Fork this repository** if prompted.
2. Change only the ambiguous wording. Use **Preview** to check that the
   label still belongs to the right example and that surrounding headings,
   lists and code blocks render correctly.
3. To practice editing only, choose **Cancel changes** now. To continue,
   select **Commit changes…** and enter a short message such as “Clarify
   what the sample report counts”. Save to a new branch in your fork.
   GitHub may call this **Propose changes**.

## 3. Check the comparison

- **Base:** `moviii/web-vuln-scanner`, branch `main` (where the change would go).
- **Head:** your fork, on the branch you just created (where your edit lives).

Check the diff for unrelated files. On **Comparing changes**, **Create pull
request** opens the form. **On the form, the same button submits it.**
If you're practicing, stop here and close the tab. Your saved commit stays
in your fork. Don't submit a practice PR.

## 4. Describe a real change

Use the form's headings. For our fictional example, the answers might be:

- **What changed?** Clarified that the total counts findings, not pages.
- **How did you check it?** Counted the three sample findings, previewed
  the caption and checked that the diff only changes the label.
- **Review notes:** The report output is unchanged.

Replace these answers with your actual work and checks. Link the real issue
with `Closes #NUMBER` only if your change resolves it. Check the boxes you
can confirm, then submit.

## 5. Respond to review

If a reviewer suggests “Findings on this page” instead, first confirm that
the count is per page. Open your fork, select the **same head branch** shown
on the PR, edit the file and commit directly to that branch. Check **Files
changed** on the existing PR and reply with what you verified. You don't
need a second PR.
