cd ~/resume-ranker
cat > README.md << 'EOF'
# Resume Ranker

An AI-powered tool that ranks PDF resumes against a job description and explains every score. Upload several resumes, paste a job description, and get a ranked shortlist showing which required skills each candidate matched and which are missing.

Built as the project-phase assignment of the Elevate Labs AIML internship.

## Features

- **PDF text extraction and cleaning** with pdfplumber, plus a text-quality check that flags scanned or badly OCR-ed files instead of ranking them unfairly
- **NLP preprocessing** with spaCy: tokenization, stop-word removal, lemmatization
- **Hybrid scoring:** 70% skill match + 30% TF-IDF text similarity
- **Explainable results:** every resume shows its matched and missing skills
- **368 recognized skills** across technology, design, marketing, finance, HR, operations and more, with aliases (for example "nodejs" and "node.js")
- **Flask web app:** drag-and-drop upload, ranked result cards with score bars, and a downloadable CSV report
- **Safeguards:** at least 2 resumes are required to produce a ranking, and the CSV export escapes spreadsheet formulas
- **Privacy-conscious:** uploaded PDFs are deleted right after text extraction, and sample resumes are excluded from this repository

## How it works

1. **Extract:** read the text of each PDF and clean it (smart quotes, bullets, hyphenated line breaks, extra whitespace).
2. **Preprocess:** remove emails, links and phone numbers, then lowercase, drop stop words and lemmatize with spaCy.
3. **Text similarity:** vectorize the job description and all resumes together with TF-IDF (unigrams and bigrams) and compare them using cosine similarity.
4. **Skill matching:** find the skills named in the job description, then check which of them each resume mentions. Whole-word matching prevents "java" from matching inside "javascript", and ambiguous words such as React, Go, R and Excel count only when capitalized.
5. **Score:**

```
final score = 0.7 x skill match + 0.3 x text similarity
skill match = matched job skills / total job skills
```

## Project structure

```
resume-ranker/
├── app.py                  Flask web app
├── run_ranker.py           command-line ranking script
├── requirements.txt
├── src/
│   ├── extractor.py        PDF text extraction, cleaning, quality check
│   ├── preprocess.py       spaCy preprocessing
│   ├── skills.py           skill dictionary and matching
│   └── ranker.py           TF-IDF + skill scoring
├── templates/
│   ├── index.html          upload page
│   └── results.html        ranked results page
└── data/
    ├── job_description.txt sample job description
    └── resumes/            put PDFs here for command-line runs (ignored by git)
```

## Getting started

Requires Python 3.10 or newer.

```bash
git clone https://github.com/uzair1355/resume-ranker.git
cd resume-ranker
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -m spacy download en_core_web_sm
python app.py
```

Then open http://127.0.0.1:5001 in your browser. Port 5001 is used because macOS reserves port 5000.

## Usage

**Web app**

1. Paste a job description.
2. Upload two or more PDF resumes (click or drag and drop).
3. Click **Rank resumes** to see the ranked cards with matched and missing skills.
4. Click **Download CSV report** to export the ranking.

**Command line**

Put PDFs in `data/resumes/`, edit `data/job_description.txt`, then run:

```bash
python run_ranker.py
```

## Sample results

Tested with a Full-Stack Python Developer job description (16 detectable skills) and three sample resumes:

| Rank | Resume | Final score | Skill match | Text similarity |
|------|--------|-------------|-------------|-----------------|
| 1 | Computer science student | 43.1 | 56.2% (9 of 16) | 12.5% |
| 2 | Python developer template | 15.9 | 18.8% (3 of 16) | 9.3% |
| 3 | Data analyst template | 5.1 | 6.2% (1 of 16) | 2.5% |

## Limitations

- The tool scores what is written on the page. A "missing" skill means it is not mentioned on the resume, not that the candidate lacks it.
- Skills come from a fixed dictionary, so unlisted skills and synonyms are missed. For example, "MySQL" is not counted as "SQL".
- The 70/30 weighting was chosen by judgement, not tuned, and the evaluation used only three sample resumes.
- Scanned resumes without a text layer need OCR. The tool currently only warns about them.

## Future improvements

- Sentence-embedding similarity (for example sentence-transformers) to match meaning instead of exact wording
- Let users add their own required skills for rare tools
- OCR support for scanned resumes
- Tune the score weights on a labeled set of resumes

## Author

Mohammad Uzair, [github.com/uzair1355](https://github.com/uzair1355)
EOF