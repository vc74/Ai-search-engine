import logging
from fastapi.concurrency import run_in_threadpool
from app.core.config import Settings
from app.schemas.discovery import CandidateDomain, CandidateRequest, CandidateResponse
from app.services.discovery.cache import DiscoveryCache
from app.services.discovery.curated import curated_for
from app.services.discovery.parquet_sampler import sample_domains

log = logging.getLogger(__name__)


class DiscoveryService:
    def __init__(self, settings: Settings):
        self.settings = settings
        self.cache = DiscoveryCache(settings.cache_ttl_seconds)

    async def candidates(self, req: CandidateRequest) -> CandidateResponse:
        limit = req.limit or self.settings.candidate_limit

        # 1) known topic -> curated domains
        curated = curated_for(req.topic)
        if curated:
            return CandidateResponse(
                topic=req.topic,
                candidates=[CandidateDomain(domain=d, source="curated")
                            for d in curated[:limit]])

        # 2) unknown topic -> cached bounded Parquet sample
        hit = self.cache.get(req.keywords)
        if hit is not None:
            return CandidateResponse(topic=req.topic, candidates=hit[:limit], cached=True)

        try:
            domains = await run_in_threadpool(sample_domains, req.keywords, self.settings)
        except Exception as e:
            log.warning("discovery failed: %s", e)
            domains = []
        result = [CandidateDomain(domain=d, source="parquet") for d in domains[:limit]]
        self.cache.set(req.keywords, result)
        return CandidateResponse(topic=req.topic, candidates=result)
