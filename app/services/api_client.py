import aiohttp

from app.config import BACKEND_URL


async def create_order(title: str):
    async with aiohttp.ClientSession() as session:
        async with session.post(
            f"{BACKEND_URL}/orders/",
            json={
                "title": title,
                "company": "Telegram Bot",
                "customerType": "Компания",
                "budget": "1000",
                "start": "2026-03-23",
                "end": "2026-03-30",
                "tags": ["bot"],
            },
        ) as response:
            data = await response.json()
            if response.status >= 400:
                raise Exception(data)
            return data


async def create_company(name: str):
    async with aiohttp.ClientSession() as session:
        async with session.post(
            f"{BACKEND_URL}/companies/",
            json={"name": name},
        ) as response:
            data = await response.json()
            if response.status >= 400:
                raise Exception(data)
            return data


async def get_orders():
    async with aiohttp.ClientSession() as session:
        async with session.get(f"{BACKEND_URL}/orders/") as response:
            data = await response.json()
            if response.status >= 400:
                raise Exception(data)
            return data


async def apply_order(order_id: str):
    async with aiohttp.ClientSession() as session:
        async with session.post(
            f"{BACKEND_URL}/orders/{order_id}/apply"
        ) as response:
            data = await response.json()
            if response.status >= 400:
                raise Exception(data)
            return data