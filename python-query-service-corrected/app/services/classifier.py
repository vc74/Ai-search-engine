import numpy as np


class TopicClassifier:
    """Cosine-similarity topic classifier over BGE embeddings."""

    def __init__(self, model, topic_examples: dict[str, list[str]], threshold: float):
        self.model = model
        self.threshold = threshold
        self.topics = list(topic_examples)
        # one centroid per topic (mean of normalized example vectors)
        centroids = []
        for topic in self.topics:
            vecs = model.encode(topic_examples[topic], normalize_embeddings=True)
            c = np.mean(vecs, axis=0)
            centroids.append(c / np.linalg.norm(c))
        self.matrix = np.vstack(centroids)  # (n_topics, dim)

    def classify(self, text: str) -> tuple[str, float]:
        v = self.model.encode(text, normalize_embeddings=True)
        scores = self.matrix @ v
        i = int(np.argmax(scores))
        score = float(scores[i])
        if score < self.threshold:
            return "other", score
        return self.topics[i], score
