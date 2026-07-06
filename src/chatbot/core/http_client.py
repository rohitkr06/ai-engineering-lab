"""HTTP client utilities."""

import httpx


async def fetch_url(url: str) -> str:
    """Fetch the response body from a URL using an async HTTP client."""
    async with httpx.AsyncClient(timeout=10.0) as client:
        response = await client.get(url)
        response.raise_for_status()
        return response.text
