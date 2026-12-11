import os
import asyncio
import logging

from dotenv import load_dotenv
from aiogram.types import Message
from aiogram import Bot , Dispatcher
from aiogram.filters import Command , CommandStart

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
dp= Dispatcher()

@dp.message(CommandStart())
async def command_start(message: Message):
    await message.answer('Hello')

async def main():
    bot=Bot(token=TOKEN)
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())

