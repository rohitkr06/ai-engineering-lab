"""Debug route tests."""

import pytest
from httpx import ASGITransport, AsyncClient

from chatbot.core.config import get_settings
from chatbot.main import app


@pytest.mark.asyncio
async def test_debug_fetch_hidden_in_production(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("ENVIRONMENT", "production")
    get_settings.cache_clear()

    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get("/debug/fetch", params={"url": "https://example.com"})

    assert response.status_code == 404
