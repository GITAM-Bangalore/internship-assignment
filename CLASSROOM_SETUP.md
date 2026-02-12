GitHub Classroom setup guide

1) Create an Organization (if not present)
   - Org name: GITAM-Bangalore

2) Create a template repository
   - Create a new repo under GITAM-Bangalore using this template directory's contents.
   - Settings: set default branch to `main`.

3) Configure repository secrets (optional now)
   - If you later enable Google Sheets push, create a Google service account with Sheets API enabled and add the service account JSON as a secret named `SERVICE_ACCOUNT_JSON`.
   - Add `SHEET_ID` as the target Google Sheet id.

4) Create a Classroom assignment
   - Visit https://classroom.github.com/ and create a new classroom tied to your organization (GITAM-Bangalore).
   - Create an "Assignment" and choose the template repo.
   - Settings recommendation:
     - Repository privacy: Private
     - Allow students to be in groups: Yes (max group size 3)
     - Starter code: Provide a starter branch if you want (optional). Using `main` is fine.
     - Due date: Set as needed. Late submissions: allow.

5) Using the assignment
   - Students follow the invite link; GitHub Classroom creates a private repo for each group.
   - When students push or open PRs, the GitHub Actions CI will run and produce `score.json` as an artifact.

6) Reviewing submissions
   - In the GitHub Actions workflow run, download the `score-json` artifact for each submission to inspect automated metrics.
   - Reviewers can add subjective scores in a central Google Sheet or in an internal review column (manual step).

7) Optional: Enable automatic sheet updates
   - Add a step in the CI to call a small script that reads score.json and appends a row to the Google Sheet using the service account.
   - Keep the service account JSON in GitHub secrets and follow least-privilege principles.

Notes
- Do not include large datasets in the repo (>100MB). For larger dataset needs, provide a signed URL download helper.
- Keep artifact retention to 60 days (configured in the workflow).
