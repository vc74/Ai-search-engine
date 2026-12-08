import re

_FILLER = re.compile(
    r"^(what is|what are|what's|who is|who are|how to|how do i|how does|"
    r"tell me about|explain|define|why is|where is)\s+", re.I)
_NON_WORD = re.compile(r"[^a-z0-9+#.\s-]")
_SPACES = re.compile(r"\s+")


def normalize(text: str) -> str:
    """'What is Java?' -> 'java'"""
    t = text.strip().lower()
    t = _FILLER.sub("", t)
    t = _NON_WORD.sub(" ", t)
    t = _SPACES.sub(" ", t).strip(" .-")
    return t
