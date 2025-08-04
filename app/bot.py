
import os
import uuid
from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor
from generator import generate_html

TOKEN = os.getenv("TELEGRAM_TOKEN")
bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

user_data = {}

@dp.message_handler(commands=["start"])
async def start(message: types.Message):
    user_data[message.from_user.id] = {}
    await message.answer("Привет! Давай создадим твой сайт. Напиши заголовок.")

@dp.message_handler(lambda m: m.from_user.id in user_data and "title" not in user_data[m.from_user.id])
async def get_title(message: types.Message):
    user_data[message.from_user.id]["title"] = message.text
    await message.answer("Теперь описание.")

@dp.message_handler(lambda m: m.from_user.id in user_data and "description" not in user_data[m.from_user.id])
async def get_description(message: types.Message):
    user_data[message.from_user.id]["description"] = message.text
    await message.answer("Скинь ссылку на изображение.")

@dp.message_handler(lambda m: m.from_user.id in user_data and "image" not in user_data[m.from_user.id])
async def get_image(message: types.Message):
    user_data[message.from_user.id]["image"] = message.text
    await message.answer("Текст кнопки (CTA).")

@dp.message_handler(lambda m: m.from_user.id in user_data and "cta_text" not in user_data[m.from_user.id])
async def get_cta_text(message: types.Message):
    user_data[message.from_user.id]["cta_text"] = message.text
    await message.answer("Ссылка кнопки.")

@dp.message_handler(lambda m: m.from_user.id in user_data and "cta_link" not in user_data[m.from_user.id])
async def get_cta_link(message: types.Message):
    user_id = message.from_user.id
    user_data[user_id]["cta_link"] = message.text

    filename = f"site_{uuid.uuid4().hex[:6]}.html"
    generate_html(user_data[user_id], filename)
    url = f"https://your-render-url.onrender.com/sites/{filename}"

    await message.answer(f"Готово! Вот ссылка на сайт:
{url}")
    del user_data[user_id]

if __name__ == "__main__":
    executor.start_polling(dp)
