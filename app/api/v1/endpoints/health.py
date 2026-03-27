from __future__ import annotations

from fastapi import APIRouter

router = APIRouter()


@router.get("", summary="Health Check")
async def health_check():
    """Returns the health status of the API."""
    return {
        "status": "ok",
        "version": "1.0.0",
        "message": "FastAPI backend is running 🚀",
    }
