import asyncio
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import Command

bot = Bot(
    token="8721805776:AAGOw7Begw29VuLkAvB4lAIykqEOMw8fFHQ",
    default=DefaultBotProperties(parse_mode="HTML")
)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: Message):
    await message.delete()
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="💵 Купить", url="https://t.me/win4pi")]
    ])
    await message.answer("<b>⚙️ Бот в разработке.</b>", reply_markup=keyboard)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())