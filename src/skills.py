"""Dictionary-based skill extraction."""

import re

# canonical skill -> aliases (all matched case-insensitively)
SKILLS = {
    # Languages
    "python": ["python", "python3"],
    "java": ["java"],
    "javascript": ["javascript", "js", "es6"],
    "typescript": ["typescript"],
    "c++": ["c++"],
    "c#": ["c#"],
    "sql": ["sql"],
    "html": ["html", "html5"],
    "css": ["css", "css3"],
    # Web frameworks
    "react": ["react", "react.js", "reactjs"],
    "next.js": ["next.js", "nextjs"],
    "node.js": ["node.js", "nodejs", "node"],
    "express": ["express", "express.js"],
    "flask": ["flask"],
    "django": ["django"],
    "fastapi": ["fastapi"],
    "tailwind": ["tailwind", "tailwind css"],
    "rest api": ["rest api", "rest apis", "restful", "restful api", "restful apis"],
    "graphql": ["graphql"],
    # Databases
    "mongodb": ["mongodb", "mongo"],
    "postgresql": ["postgresql", "postgres"],
    "mysql": ["mysql"],
    "redis": ["redis"],
    "firebase": ["firebase"],
    # Tools and cloud
    "git": ["git"],
    "github": ["github"],
    "docker": ["docker"],
    "kubernetes": ["kubernetes", "k8s"],
    "aws": ["aws", "amazon web services"],
    "azure": ["azure"],
    "gcp": ["gcp", "google cloud"],
    "linux": ["linux"],
    "ci/cd": ["ci/cd", "cicd"],
    "postman": ["postman"],
    "jira": ["jira"],
    "agile": ["agile", "scrum"],
    "unit testing": ["unit testing", "unit tests", "pytest", "jest", "junit"],
    # Data and ML
    "machine learning": ["machine learning", "ml"],
    "deep learning": ["deep learning"],
    "nlp": ["nlp", "natural language processing"],
    "computer vision": ["computer vision", "opencv"],
    "pandas": ["pandas"],
    "numpy": ["numpy"],
    "scikit-learn": ["scikit-learn", "sklearn"],
    "tensorflow": ["tensorflow"],
    "keras": ["keras"],
    "pytorch": ["pytorch"],
    "spacy": ["spacy"],
    "streamlit": ["streamlit"],
    "data analysis": ["data analysis", "data analytics"],
    "tableau": ["tableau"],
    "power bi": ["power bi", "powerbi"],
    "excel": ["excel"],
}


def _compile(alias: str) -> re.Pattern:
    # Not preceded/followed by a word char, "+" or "#", so "java" won't match
    # inside "javascript" and "c" tricks are avoided. A leading "." is also
    # blocked so "node.js" doesn't count as the alias "js".
    return re.compile(r"(?<![\w+#.])" + re.escape(alias) + r"(?![\w+#])", re.IGNORECASE)


_PATTERNS = {
    skill: [_compile(a) for a in aliases] for skill, aliases in SKILLS.items()
}


def extract_skills(text: str) -> set[str]:
    """Return the set of canonical skills mentioned in the text."""
    return {
        skill
        for skill, patterns in _PATTERNS.items()
        if any(p.search(text) for p in patterns)
    }