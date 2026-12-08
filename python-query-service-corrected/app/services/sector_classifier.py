"""Sector classification: technology | medical | both | auto.

Extends the existing TopicClassifier to support the two top-level sectors
plus a 'both' and 'auto' mode.
"""
import re
from app.services.classifier import TopicClassifier

_MEDICAL_KEYWORDS = re.compile(
    r"\b(symptom|diagnosis|treatment|drug|medicine|disease|clinical|patient|"
    r"therapy|vaccine|dosage|side\s*effect|surgery|cancer|diabetes|blood|"
    r"cardiology|neurology|oncology|dermatology|nutrition|heart|virus|infection|"
    r"antibody|immunology|epidemiology|pathology|pharmacology|hospital|physician)\b",
    re.I,
)
_TECH_KEYWORDS = re.compile(
    r"\b(programming|software|algorithm|code|python|java|javascript|api|"
    r"database|cloud|server|network|cybersecurity|machine\s*learning|"
    r"artificial\s*intelligence|deep\s*learning|neural|gpu|kubernetes|docker|"
    r"framework|library|compiler|devops|git|linux|windows)\b",
    re.I,
)

# Map existing topic → sector
_TOPIC_TO_SECTOR = {
    "programming": "technology",
    "ai": "technology",
    "technology": "technology",
    "health": "medical",
    "education": "both",
    "other": "auto",
}


def classify_sector(
    normalized_query: str,
    requested_sector: str,
    classifier: TopicClassifier | None = None,
) -> str:
    """
    Args:
        normalized_query: already-normalized user query
        requested_sector: user's explicit choice — technology | medical | both | auto
        classifier: optional existing TopicClassifier for embedding-based help

    Returns:
        Resolved sector string: 'technology' | 'medical' | 'both'
    """
    # Explicit non-auto choices win immediately
    if requested_sector in ("technology", "medical", "both"):
        return requested_sector

    # Auto-detect: try embedding classifier first
    if classifier:
        topic, score = classifier.classify(normalized_query)
        if score >= 0.5:
            sector = _TOPIC_TO_SECTOR.get(topic, "auto")
            if sector != "auto":
                return sector

    # Fallback: keyword heuristics
    has_tech = bool(_TECH_KEYWORDS.search(normalized_query))
    has_med = bool(_MEDICAL_KEYWORDS.search(normalized_query))

    if has_tech and has_med:
        return "both"
    if has_med:
        return "medical"
    if has_tech:
        return "technology"
    return "both"  # default: search everywhere
