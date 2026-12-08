"""Extended query normalizer — wraps the existing normalizer with unicode and length handling."""
import unicodedata
import re
from app.services.normalizer import normalize as _base_normalize

_MULTI_SPACE = re.compile(r"\s+")


def normalize_query(text: str, max_length: int = 500) -> str:
    """Full normalization pipeline:
    1. NFKC unicode normalization
    2. Truncate to max_length
    3. Base normalizer (strip fillers, lowercase, remove punctuation)
    4. Collapse whitespace
    """
    # 1. Unicode NFKC — converts ＡＩ → AI, etc.
    text = unicodedata.normalize("NFKC", text)
    # 2. Truncate before heavy processing
    text = text[:max_length]
    # 3. Base normalizer
    text = _base_normalize(text)
    # 4. Final whitespace collapse
    text = _MULTI_SPACE.sub(" ", text).strip()
    return text or text.strip().lower()
