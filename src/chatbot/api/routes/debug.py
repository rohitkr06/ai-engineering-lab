"""Development-only debug routes."""

import httpx
from fastapi import APIRouter, Depends, HTTPException, Query

from chatbot.core.config import Settings, get_settings
from chatbot.core.http_client import fetch_url

router = APIRouter(prefix="/debug", tags=["debug"])


@router.get("/fetch")
async def debug_fetch(
    url: str = Query(..., description="URL to fetch"),
    settings: Settings = Depends(get_settings),
) -> dict[str, str]:
    if settings.environment != "development":
        raise HTTPException(status_code=404, detail="Not found")

    try:
        body = await fetch_url(url)
    except httpx.HTTPError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc

    return {"url": url, "body": body[:1000]}
