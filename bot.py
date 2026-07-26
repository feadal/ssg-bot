import asyncio

from aiogram import Bot, Dispatcher
from aiogram.client.session.aiohttp import AiohttpSession

from config import BOT_TOKEN, PROXY
from database import init_db
from handlers import admin, user


async def main():
    init_db()
    session = AiohttpSession(proxy=PROXY) if PROXY else None
    bot = Bot(BOT_TOKEN, session=session)
    dp = Dispatcher()
    dp.include_router(admin.router)
    dp.include_router(user.router)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
