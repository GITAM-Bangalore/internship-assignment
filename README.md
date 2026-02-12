# Internship Assignment Template

This repository is a template for GitHub Classroom assignments for the GITAM-Bangalore internship program.

Branch: `main`

Structure:
- README.md (this file)
- assignment.md (assignment spec given to students)
- data/ (small dataset <=100MB)
- src/ (starter code)
- tests/ (unit tests and evaluation harness)
- .github/workflows/ci.yml (GitHub Actions workflow to run tests & scoring)
- scoring.py (evaluation and scoring helper)

How to use
1. Create a GitHub Classroom assignment and link this repo as the template.
2. Configure GitHub Secrets in the template repo (if you enable Google Sheets later): SERVICE_ACCOUNT_JSON and SHEET_ID.
3. Students will receive a private repo per group. They should work on branch `main` and open a PR when ready.
4. The GitHub Actions CI will run tests and produce `score.json` as an artifact.

Scoring (default weights):
- Automated tests & eval: 50%
- Code quality & style: 10%
- Writeup & reproducibility: 20%
- Reviewer subjective score: 20% (manual)

Artifact retention: 60 days (set in the workflow)

See assignment.md for the assignment description and tests/ for examples of how evaluation is performed.
