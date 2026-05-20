import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.client.session.aiohttp import AiohttpSession

from app.config import BOT_TOKEN, BACKEND_URL

from app.handlers.start import router as start_router
from app.handlers.order import router as order_router
from app.handlers.guest import router as guest_router
from app.handlers.user import router as user_router
from app.handlers.admin import router as admin_router


async def main():
    logging.basicConfig(level=logging.INFO)

    print("Bot starting...")
    print("BOT_TOKEN exists:", bool(BOT_TOKEN))
    print("BACKEND_URL:", BACKEND_URL)

    session = AiohttpSession()

    bot = Bot(
        token=BOT_TOKEN,
        session=session
    )

    dp = Dispatcher(
        storage=MemoryStorage()
    )

    # ================= ROUTERS =================
    dp.include_router(start_router)

    # ВАЖНО:
    # user_router должен быть ВЫШЕ guest_router
    # иначе guest.py перехватывает все message
    dp.include_router(user_router)

    dp.include_router(guest_router)

    dp.include_router(admin_router)

    dp.include_router(order_router)

    print("Polling started...")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())