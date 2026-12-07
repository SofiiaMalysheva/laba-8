import random

from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

game_router = Router()


# Стани гри
class Game(StatesGroup):
    guessing = State()


# Слова та підказки
WORDS = [
    {
        "word": "Ехо",
        "hint1": "Воно повертає те, що вже було, але нічого не створює.",
        "hint2": "Його можна почути, але неможливо побачити ."
    },
    {
        "word": "Навушники",
        "hint1": "Дозволяють бути далеко від навколишнього світу, залишаючись на тому самому місці.",
        "hint2": "Створюють особистий простір без стін."
    },
    {
        "word": "Ілюзія",
        "hint1": "Те, що змушує сумніватися у власному сприйнятті.",
        "hint2": "Існує доти, доки ти в неї віриш."
},
    {
        "word": "Ностальгія",
        "hint1": "Почуття, спрямоване в напрямку, куди неможливо повернутися.",
        "hint2": "Може робити минуле приємнішим, ніж воно було."
    },
    {
        "word": "Дежавю",
        "hint1": "Відчуття, ніби теперішнє вже колись відбувалося.",
        "hint2": "Може виникнути без реального спогаду про подію."
    },
]


# Початок гри
@game_router.message(Command("play"))
async def play_game(message: Message, state: FSMContext):

    selected = random.choice(WORDS)

    await state.set_state(Game.guessing)

    await state.update_data(
        word=selected["word"],
        hint1=selected["hint1"],
        hint2=selected["hint2"],
        hint_used=0
    )

    await message.answer(
        "🎮 Гру розпочато!\n\n"
        "Я загадав слово. Спробуй його відгадати!\n\n"
        f"Перша підказка: {selected['hint1']}\n\n"
        "Введи свою відповідь."
    )


# Додаткова підказка
@game_router.message(Command("hint"))
async def give_hint(message: Message, state: FSMContext):

    if await state.get_state() != Game.guessing.state:
        await message.answer("Спочатку розпочни гру командою /play")
        return

    data = await state.get_data()

    if data["hint_used"] == 0:
        await message.answer(
            f"💡 Друга підказка: {data['hint2']}"
        )

        await state.update_data(hint_used=1)

    else:
        await message.answer(
            "Ти вже використав усі підказки! Спробуй відгадати слово."
        )


# Завершення гри
@game_router.message(Command("stop"))
async def stop_game(message: Message, state: FSMContext):

    if await state.get_state() == Game.guessing.state:
        await state.clear()
        await message.answer("Гру завершено! 👋")
    else:
        await message.answer("Зараз ти не граєш.")


# Перевірка відповіді
@game_router.message(Game.guessing, F.text)
async def check_answer(message: Message, state: FSMContext):

    data = await state.get_data()

    answer = message.text.strip().casefold()

    if answer == data["word"].casefold():

        await message.answer(
            "🎉 Правильно! Ти відгадав слово!\n\n"
            "Вітаю з перемогою! 🏆\n\n"
            "Щоб зіграти ще раз, введи /play"
        )

        await state.clear()

    else:
        await message.answer(
            "❌ Неправильно! Спробуй ще раз.\n\n"
            "Можеш скористатися командою /hint"
        )
