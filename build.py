"""Build step: turns students.json into a static web page in dist/."""

import html
import json
import os
from pathlib import Path

from grades.core import report

ROOT = Path(__file__).parent


def render(rows: list[dict], env: str, sha: str, run: str) -> str:
    body = "\n".join(
        f"<tr><td>{html.escape(r['name'])}</td><td>{r['average']}</td><td>{r['grade']}</td></tr>"
        for r in rows
    )
    footer = f"Environment: {env} | Commit: {sha[:7]} | Run: #{run}"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CI/CD Python Grades</title>
<style>
body {{ font-family: system-ui, sans-serif; max-width: 480px; margin: 40px auto; padding: 0 16px; }}
table {{ width: 100%; border-collapse: collapse; }}
th, td {{ border-bottom: 1px solid #ddd; padding: 8px; text-align: left; }}
footer {{ margin-top: 24px; font-size: 12px; color: #666; }}
</style>
</head>
<body>
<h1>Student Grades</h1>
<table>
<tr><th>Name</th><th>Average</th><th>Grade</th></tr>
{body}
</table>
<footer>{html.escape(footer)}</footer>
</body>
</html>
"""


def main() -> None:
    students = json.loads((ROOT / "students.json").read_text(encoding="utf-8"))
    page = render(
        report(students),
        env=os.getenv("APP_ENV", "local"),
        sha=os.getenv("COMMIT_SHA", "dev"),
        run=os.getenv("RUN_NUMBER", "0"),
    )
    out = ROOT / "dist"
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(page, encoding="utf-8")
    print(f"Built {out / 'index.html'}")


if __name__ == "__main__":
    main()
