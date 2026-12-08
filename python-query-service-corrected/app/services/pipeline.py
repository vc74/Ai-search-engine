from app.core.config import Settings
from app.schemas.query import QueryAnalysis
from app.services.classifier import TopicClassifier
from app.services.keywords import extract_keywords
from app.services.normalizer import normalize
from app.services.sector_mapper import to_sector


class AnalysisPipeline:
    def __init__(self, classifier: TopicClassifier, settings: Settings):
        self.classifier = classifier
        self.settings = settings

    def analyze(self, query: str) -> QueryAnalysis:
        normalized = normalize(query) or query.strip().lower()
        keywords = extract_keywords(normalized) or [normalized]
        topic, score = self.classifier.classify(normalized)
        return QueryAnalysis(
            original_query=query,
            normalized_query=normalized,
            keywords=keywords,
            topic=topic,
            sector=to_sector(topic),
            confidence=round(score, 4),
        )
