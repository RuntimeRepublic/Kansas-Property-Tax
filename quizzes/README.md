For entertainment and educational purposes only. Not legal or tax advice. Information is valid only as of the date it was last checked and is not valid after that date.

# Quizzes

> **Disclaimer.** Every quiz is for entertainment and educational purposes only. It is not legal or tax advice. Each quiz is valid only as of its `validated` date and is not valid after that date. Laws, forms and deadlines change. Confirm with the official source before you act.

Quiz files for the 200-County Challenge. This folder is the master copy. BlueprintLiberty.com reads these files and shows them; it never stores its own version.

| File | Use | Pass |
| --- | --- | --- |
| [kansas-learned.json](kansas-learned.json) | Step 3 "Learned": every member of a Kansas county team passes it | 8 of 10 |

## Rules

1. Every quiz has a `validated` date (the day its answers were checked) and shows the disclaimer above, with that date, at the top and bottom.
2. Every answer links to an official source: ksrevisor.gov, ksrevenue.gov, bota.kansas.gov, or a county appraiser site.
3. A question changes only by reviewed pull request. If a law changes, fix the question here and every county page updates.
4. A quiz that has not been checked against its sources stays out of the site (`"status"` says so).
5. Scores only. The site records pass or fail and a score per member. It never shows a person's answers in public.

## Format

Each file has `id`, `title`, `state`, `pass_score`, `status`, `validated`, `disclaimer` and a list of `questions`. Each question has `id`, `question`, `choices`, `answer` (the index of the right choice, starting at 0), `explanation` and `source`.

Another state copies this format into `quizzes/<state>-learned.json` in its own hub repo.
