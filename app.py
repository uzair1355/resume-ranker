"""Flask web app: upload resumes, rank them, download a CSV report."""

import csv
import io
import tempfile
import uuid
from pathlib import Path

from flask import Flask, Response, abort, render_template, request
from werkzeug.utils import secure_filename

from src.extractor import extract_resume
from src.ranker import rank_resumes
from src.skills import parse_custom_skills

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 32 * 1024 * 1024

JD_PATH = Path("data/job_description.txt")
DEFAULT_JD = JD_PATH.read_text() if JD_PATH.exists() else ""

_REPORTS = {}
_MAX_REPORTS = 50


def _safe_cell(value):
    s = str(value)
    return "'" + s if s[:1] in ("=", "+", "-", "@") else s


@app.route("/")
def index():
    return render_template("index.html", jd=DEFAULT_JD, error=None)


@app.route("/rank", methods=["POST"])
def rank():
    jd = request.form.get("jd", "").strip()
    extra = parse_custom_skills(request.form.get("extra_skills", ""))
    files = [
        f for f in request.files.getlist("resumes")
        if f.filename and f.filename.lower().endswith(".pdf")
    ]
    if not jd or not files:
        return render_template(
            "index.html", jd=jd,
            error="Add a job description and at least one PDF resume.",
        ), 400

    if len(files) < 2:
        return render_template(
            "index.html", jd=jd,
            error="Minimum 2 resumes required to show a ranking for this job description.",
        ), 400

    resumes = []
    with tempfile.TemporaryDirectory() as tmp:
        for i, f in enumerate(files):
            name = secure_filename(f.filename) or f"resume_{i}.pdf"
            path = Path(tmp) / f"{i}_{name}"
            f.save(path)
            try:
                resume = extract_resume(str(path))
            except Exception:
                resume = {"text": "", "word_count": 0, "is_scanned": True, "quality": 0.0}
            resume["filename"] = name
            resumes.append(resume)

    try:
        ranked = rank_resumes(jd, resumes, extra)
    except ValueError as e:
        return render_template("index.html", jd=jd, error=str(e)), 400

    token = uuid.uuid4().hex
    _REPORTS[token] = ranked
    if len(_REPORTS) > _MAX_REPORTS:
        _REPORTS.pop(next(iter(_REPORTS)))
    return render_template("results.html", ranked=ranked, token=token)


@app.route("/download/<token>")
def download(token):
    ranked = _REPORTS.get(token)
    if ranked is None:
        abort(404)
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["Rank", "File", "Final score", "Skill match %",
                     "Text similarity %", "Matched skills", "Missing skills", "Warning"])
    for i, r in enumerate(ranked, start=1):
        writer.writerow([
            i, _safe_cell(r["filename"]), r["score"], r["skill_score"], r["text_score"],
            _safe_cell(", ".join(r["matched"])), _safe_cell(", ".join(r["missing"])),
            _safe_cell(r["warning"]),
        ])
    return Response(
        buf.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment; filename=resume_ranking_report.csv"},
    )


if __name__ == "__main__":
    app.run(debug=True, port=5001)
