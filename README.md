# CI/CD Python Grades

A small grade report generator (Python) whose real subject is its GitHub Actions workflows.

| Workflow | Runs on | What it does |
| --- | --- | --- |
| `ci.yml` | push, pull request, manual, weekly | lint, test (matrix), security scan, build, artifact, failure report |
| `deploy-pages.yml` | push to `main`, manual | test, build, deploy to GitHub Pages |
| `deploy-vercel.yml` | push to `main`, manual | deploy to Vercel (skipped until the 3 secrets are set) |
| `events.yml` | new issue, new release, manual | writes a run summary |

```bash
pip install -r requirements-dev.txt
ruff check .
pytest
python build.py   # writes dist/index.html
```

Full explanation (Arabic): [EXPLANATION.pdf](EXPLANATION.pdf)
