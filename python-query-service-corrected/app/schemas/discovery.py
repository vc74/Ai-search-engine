from pydantic import BaseModel, Field


class CandidateRequest(BaseModel):
    keywords: list[str] = Field(min_length=1)
    topic: str = "other"
    limit: int | None = Field(default=None, ge=1, le=50)


class CandidateDomain(BaseModel):
    domain: str
    source: str  # "curated" | "parquet"


class CandidateResponse(BaseModel):
    topic: str
    candidates: list[CandidateDomain]
    cached: bool = False
