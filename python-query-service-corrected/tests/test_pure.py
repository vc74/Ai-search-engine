from app.services.keywords import extract_keywords
from app.services.normalizer import normalize
from app.services.sector_mapper import to_sector


def test_normalize():
    assert normalize("What is Java?") == "java"
    assert normalize("How to learn C++ fast?") == "learn c++ fast"


def test_keywords():
    assert "machine" in extract_keywords("machine learning basics")
    assert "machine learning" in extract_keywords("machine learning basics")


def test_sector():
    assert to_sector("ai") == "technology"
    assert to_sector("health") == "health"
    assert to_sector("education") == "general"
    assert to_sector("other") == "general"
