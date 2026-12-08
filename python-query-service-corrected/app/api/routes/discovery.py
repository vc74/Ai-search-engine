from fastapi import APIRouter, Depends
from app.api.deps import get_discovery
from app.schemas.discovery import CandidateRequest, CandidateResponse

router = APIRouter(prefix="/api/v1/discovery", tags=["discovery"])


@router.post("/candidates", response_model=CandidateResponse)
async def candidates(body: CandidateRequest, discovery=Depends(get_discovery)):
    return await discovery.candidates(body)
