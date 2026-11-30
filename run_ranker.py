from pathlib import Path

from src.extractor import extract_all
from src.ranker import rank_resumes

jd = Path("data/job_description.txt").read_text()
resumes = extract_all("data/resumes")

for i, r in enumerate(rank_resumes(jd, resumes), start=1):
    print(f"#{i}  {r['filename']}")
    print(f"    Final {r['score']} | Skills {r['skill_score']} | Text {r['text_score']} | Quality {r['quality']}")
    print(f"    Matched: {', '.join(r['matched']) or '-'}")
    print(f"    Missing: {', '.join(r['missing']) or '-'}")
    if r["warning"]:
        print(f"    WARNING: {r['warning']}")
    print()
