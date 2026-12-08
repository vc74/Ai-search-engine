from app.data.topics import DEFAULT_SECTOR, SECTOR_MAP


def to_sector(topic: str) -> str:
    return SECTOR_MAP.get(topic, DEFAULT_SECTOR)
