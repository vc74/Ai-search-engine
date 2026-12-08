from app.data.topics import CURATED_DOMAINS


def curated_for(topic: str) -> list[str]:
    return list(CURATED_DOMAINS.get(topic, []))
