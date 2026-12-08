from fastapi import APIRouter, Request

router = APIRouter()


@router.get("/health")
async def health(request: Request):
    return {
        "status": "healthy",
        "model_loaded": getattr(request.app.state, "pipeline", None) is not None,
    }
