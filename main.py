import os
import asyncio
import logging
from datetime import datetime
from dotenv import load_dotenv
from aiogram.types import Message
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command, CommandStart

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")
dp = Dispatcher()
IMAGE = "https://img.magnific.com/free-photo/cheerful-woman-t-shirt-showing-thumb-up-smiling-approve-like-girl-with-short-hair-natural-look-praise-good-work-standing-white-wall_176420-34361.jpg"


@dp.message(CommandStart())
async def command_start(message: Message):
    await message.answer('Hello')


@dp.message(Command("help"))
async def command_help(message: Message):
    await message.answer('How can I help you?')


@dp.message(Command("time"))
async def time(message: Message):
    await message.answer(str(datetime.now()))

@dp.message(Command("calc"))
async def command_calc(message: Message):
    ok = message.text.replace("/calc", "").strip()
    if not ok:
        await message.reply("введите пример")
        return
    try:
        answerr = eval(ok)
        await message.reply(str(answerr))
    except Exception:
        await message.reply("ошибкаааа")



@dp.message(F.photo)
async def get_photo(message: Message):
    await message.answer_photo(IMAGE, caption='wow')

@dp.message(Command("about"))
async def command_about(message: Message):
    await message.answer('Hi! My name is Fariza. Here is Farzona near with me')

@dp.message(F.text)
async def get_text(message: Message):
    if message.text == "hi" or message.text == 'salom':
        await message.reply('Hi')
    elif message.text == "whats up":
        await message.reply('good')
    else:
        await message.reply('auauauau')

async def main():
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
