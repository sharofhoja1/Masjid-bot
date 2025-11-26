from aiogram import types, Dispatcher
from utils.namoz_times import get_namoz_times

async def namoz_handler(message: types.Message):
    times = get_namoz_times()
    await message.answer(times, parse_mode="Markdown")

def register_namoz_handlers(dp: Dispatcher):
    dp.message.register(namoz_handler, lambda msg: msg.text == "Namoz vaqtlari🧎")
