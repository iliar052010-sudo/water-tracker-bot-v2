import asyncio
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message
from dotenv import load_dotenv

from storage import add_water, set_goal, get_stats

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


@dp.message(Command("start"))
async def start_handler(message: Message):
    await message.answer(
        "Привет 👋\n"
        "Я бот для воды 💧\n\n"
        "/goal 2500\n"
        "/stats\n\n"
        "или просто число (300)"
    )


@dp.message(Command("help"))
async def help_handler(message: Message):
    await message.answer(
        "/goal 2500 — цель\n"
        "/stats — статистика\n"
        "300 — добавить воду"
    )


@dp.message(Command("goal"))
async def goal_handler(message: Message):
    parts = message.text.split()

    if len(parts) != 2 or not parts[1].isdigit():
        await message.answer("Пример: /goal 2500")
        return

    set_goal(message.from_user.id, int(parts[1]))
    await message.answer(f"Цель: {parts[1]}")


@dp.message(Command("stats"))
async def stats_handler(message: Message):
    stats = get_stats(message.from_user.id)

    left = stats["goal"] - stats["water"]
    if left < 0:
        left = 0

    await message.answer(
        f"Выпито: {stats['water']}\n"
        f"Цель: {stats['goal']}\n"
        f"Осталось: {left}"
    )


@dp.message()
async def water_handler(message: Message):

    if not message.text or not message.text.isdigit():
        await message.answer("Отправь число, например 300")
        return

    amount = int(message.text)

    user = add_water(message.from_user.id, amount)

    left = user["goal"] - user["water"]
    if left < 0:
        left = 0

    await message.answer(
        f"+{amount}\n"
        f"Всего: {user['water']}\n"
        f"Осталось: {left}"
    )


async def main():
    print("Бот запущен...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())