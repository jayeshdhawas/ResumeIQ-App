import re


SKILL_PATTERNS = {
    "Python": r"\bpython\b",
    "Java": r"\bjava\b",
    "JavaScript": r"\bjavascript\b",
    "TypeScript": r"\btypescript\b",
    "C++": r"(?<!\w)c\+\+(?!\w)",
    "C#": r"(?<!\w)c#(?!\w)",
    "SQL": r"\bsql\b",
    "React": r"\breact(?:\.js)?\b",
    "Node.js": r"\bnode\s*\.\s*js\b",
    "FastAPI": r"\bfastapi\b",
    "Flask": r"\bflask\b",
    "Django": r"\bdjango\b",
    "REST API": r"\brest\s+apis?\b",
    "PostgreSQL": r"\bpostgres(?:ql)?\b",
    "MySQL": r"\bmysql\b",
    "MongoDB": r"\bmongodb\b",
    "Docker": r"\bdocker\b",
    "AWS": r"\baws\b",
    "Azure": r"\bazure\b",
    "Git": r"\bgit\b",
    "GitHub": r"\bgithub\b",
    "Linux": r"\blinux\b",
    "Machine Learning": r"\bmachine\s+learning\b",
    "Deep Learning": r"\bdeep\s+learning\b",
    "TensorFlow": r"\btensorflow\b",
    "PyTorch": r"\bpytorch\b",
    "HTML": r"\bhtml\b",
    "CSS": r"\bcss\b",
}


def extract_skills(text: str) -> list[str]:
    """Detect canonical skills in text using case-insensitive patterns."""
    return [
        skill
        for skill, pattern in SKILL_PATTERNS.items()
        if re.search(pattern, text, flags=re.IGNORECASE)
    ]
