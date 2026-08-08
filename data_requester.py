import httpx
import asyncio
from collections.abc import AsyncGenerator
from common.utils import get_links
from data.config import JSON_FILEPATH, HEADERS

data = get_links(JSON_FILEPATH)

async def fetch_page(client: httpx.AsyncClient, url: str, name: str) -> dict[str, str]:
        try:
            response = await client.get(url, timeout=5.0, headers=HEADERS)
            return {"name": name, "html": response.text}
        except Exception as e:
            return {"name": name, "html": f"Error: {e}"}

async def tasker() -> AsyncGenerator[dict[str, str], None]:
    async with httpx.AsyncClient(http2=True) as client:
        tasks = [fetch_page(client, element["link"], element["name"]) for element in data]

        for ready in asyncio.as_completed(tasks):
            html = await ready
            yield html