"""Health and readiness endpoints verifying model singleton and PostgreSQL."""

from __future__ import annotations

from fastapi import APIRouter, Request, status
from fastapi.responses import JSONResponse

from backend.database import DatabaseManager
from backend.schemas import ErrorResponse, HealthResponse
from backend.services.inference_service import InferenceService

router = APIRouter(tags=["health"])


def _build_snapshot(request: Request) -> dict[str, object]:
    """Collect model and database readiness status into a health snapshot."""
    inference: InferenceService = request.app.state.inference
    db: DatabaseManager = request.app.state.db
    snap = inference.health_snapshot()
    db_ok, db_err = db.check_connectivity()
    snap["db_connected"] = db_ok
    snap["db_error"] = db_err
    snap["status"] = "ok" if (snap["model_loaded"] and db_ok) else "degraded"
    return snap


@router.get("/health", response_model=HealthResponse)
async def health(request: Request) -> HealthResponse:
    """Return process health plus model and PostgreSQL status."""
    return HealthResponse(**_build_snapshot(request))


@router.get(
    "/ready",
    response_model=HealthResponse,
    responses={status.HTTP_503_SERVICE_UNAVAILABLE: {"model": ErrorResponse}},
)
async def ready(request: Request) -> HealthResponse | JSONResponse:
    """Return 200 only when both the model singleton and PostgreSQL are ready."""
    snap = _build_snapshot(request)
    if not snap["model_loaded"] or not snap["db_connected"]:
        return JSONResponse(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            content={
                "error": {
                    "code": "service_not_ready",
                    "message": "Model or PostgreSQL database is not ready.",
                    "details": {
                        "model_loaded": snap["model_loaded"],
                        "db_connected": snap["db_connected"],
                        "startup_error": snap["startup_error"],
                        "db_error": snap["db_error"],
                    },
                }
            },
        )
    return HealthResponse(**snap)
