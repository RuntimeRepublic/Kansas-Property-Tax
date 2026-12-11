Education only. Not legal or tax advice.

# Quizzes

Quiz files for the 200-County Challenge. This folder is the master copy. BlueprintLiberty.com reads these files and shows them; it never stores its own version.

| File | Use | Pass |
| --- | --- | --- |
| [kansas-learned.json](kansas-learned.json) | Step 3 "Learned": every member of a Kansas county team passes it | 8 of 10 |

## Rules

1. Every answer links to an official source: ksrevisor.gov, ksrevenue.gov, bota.kansas.gov, or a county appraiser site.
2. A question changes only by reviewed pull request. If a law changes, fix the question here and every county page updates.
3. A quiz that has not been checked against its sources stays out of the site (`"status"` says so).
4. Scores only. The site records pass or fail and a score per member. It never shows a person's answers in public.

## Format

Each file has `id`, `title`, `state`, `pass_score`, `status`, `disclaimer` and a list of `questions`. Each question has `id`, `question`, `choices`, `answer` (the index of the right choice, starting at 0), `explanation` and `source`.

Another state copies this format into `quizzes/<state>-learned.json` in its own hub repo.
