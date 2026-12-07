from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

start_router = Router()


@start_router.message(Command("start"))
async def start_command(message: Message):
    await message.answer(
        "Привіт! 👋\n\n"
        "Ласкаво просимо до гри Guess the Word! 🎮\n\n"
        "Тобі потрібно відгадати загадане слово "
        "за допомогою підказок.\n\n"
        "Команди бота:\n"
        "/play — почати гру\n"
        "/hint — отримати підказку\n"
        "/stop — завершити гру\n"
    )
