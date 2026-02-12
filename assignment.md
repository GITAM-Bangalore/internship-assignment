Internship Assignment — Python ML Project

Objective
Build a compact ML solution for the provided dataset. The task focuses on data cleaning, feature engineering, a simple baseline model, evaluation, and reproducibility.

Deliverables (group of 2–3 students)
- A working solution in `src/` that trains and evaluates a model.
- A `README.md` with instructions to reproduce results locally (dependencies, commands).
- A `requirements.txt` listing Python dependencies.
- A brief write-up (REPORT.pdf or REPORT.md) describing approach, features, results, and next steps.
- All code and model artifacts under 100MB in total.

Evaluation
- Automated tests (unit tests and evaluation script) will run in CI and produce a `score.json` with breakdown.
- Reviewers will add subjective scores; final ranking combines automated and reviewer scores per the rubric.

Getting started
1. Clone the repo and explore `src/` and `data/`.
2. Install dependencies: `pip install -r requirements.txt`.
3. Run tests locally: `pytest -q`.
4. To run the evaluation script: `python scoring.py --data data/ --output results.json`.

Notes and rules
- Work as a team (2–3 per project). Use a single repository and collaborate via branches/PRs.
- Late submissions are allowed but flagged by date in the CI logs.
- Keep large data out of the repo; this assignment includes a small dataset in `data/` for convenience.

Good luck! Be sure to include reproducible commands in the README.
