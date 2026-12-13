"""Build step: turns students.json into a static web page in dist/."""

import html
import json
import os
import shutil
from pathlib import Path

from grades.core import passed, report, summary

ROOT = Path(__file__).parent


def render_row(row: dict) -> str:
    status = "pass" if passed(row) else "fail"
    return (
        f'<tr class="{status}"><td>{html.escape(row["name"])}</td>'
        f"<td>{row['average']}</td><td>{row['grade']}</td></tr>"
    )


def render_card(title: str, value: object) -> str:
    return f'<div class="card"><b>{html.escape(str(value))}</b><span>{title}</span></div>'


def render(rows: list[dict], env: str, sha: str, run: str) -> str:
    stats = summary(rows)
    cards = "".join(
        [
            render_card("Students", stats["students"]),
            render_card("Class average", stats["class_average"]),
            render_card("Top student", stats["top"]),
            render_card("Pass rate", f"{stats['pass_rate']}%"),
        ]
    )
    body = "\n".join(render_row(row) for row in rows)
    footer = f"Environment: {env} | Commit: {sha[:7]} | Run: #{run}"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CI/CD Python Grades</title>
<link rel="stylesheet" href="style.css">
</head>
<body>
<main>
<header><h1>Student Grades</h1><button id="theme" type="button">Dark mode</button></header>
<section class="cards">{cards}</section>
<input id="search" type="search" placeholder="Search by name" aria-label="Search by name">
<table>
<thead><tr><th>Name</th><th>Average</th><th>Grade</th></tr></thead>
<tbody>
{body}
</tbody>
</table>
<p id="empty" hidden>No student found</p>
<footer>{html.escape(footer)}</footer>
</main>
<script src="script.js"></script>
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
    # CSS and JavaScript are copied as they are, next to the generated page
    shutil.copytree(ROOT / "static", out, dirs_exist_ok=True)
    (out / "index.html").write_text(page, encoding="utf-8")
    print(f"Built {out / 'index.html'}")


if __name__ == "__main__":
    main()
