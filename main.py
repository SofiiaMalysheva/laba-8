import asyncio
import os

from aiogram import Bot
from dotenv import load_dotenv

from bot import dp

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")


async def main():
    if not TOKEN:
        raise ValueError("Токен не знайдено у файлі .env")

    bot = Bot(token=TOKEN)

    print("Бот запущений!")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
import asyncio

from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

from config import BOT_TOKEN
from handlers.start import start_router
from handlers.game import game_router


async def main():

    bot = Bot(token=BOT_TOKEN)

    dp = Dispatcher(storage=MemoryStorage())

    # Підключення роутерів
    dp.include_router(start_router)
    dp.include_router(game_router)

    print("Бот успішно запущений!")

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
