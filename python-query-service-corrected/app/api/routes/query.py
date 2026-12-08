from fastapi import APIRouter, Depends, HTTPException
from fastapi.concurrency import run_in_threadpool
from app.api.deps import get_orchestrator, get_pipeline
from app.schemas.query import QueryRequest, SearchResponse
from app.services.orchestrator_client import OrchestratorError

router = APIRouter(prefix="/api/v1/query", tags=["query"])


@router.post("/analyze", response_model=SearchResponse)
async def analyze(body: QueryRequest,
                  pipeline=Depends(get_pipeline),
                  orchestrator=Depends(get_orchestrator)):
    # embedding is CPU-bound: keep it off the event loop
    analysis = await run_in_threadpool(pipeline.analyze, body.query)
    try:
        results = await orchestrator.search(analysis)
    except OrchestratorError as e:
        raise HTTPException(status_code=502, detail=str(e))
    return SearchResponse(analysis=analysis, results=results)
