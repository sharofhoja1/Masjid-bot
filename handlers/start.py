from aiogram import types, Dispatcher
from aiogram.filters import Command
from keyboards.default import keyboard

async def start_handler(message: types.Message):
    await message.answer(
        "Assalomu aleykum!\nHasan Ibn Sobit Jome Masjidi botiga xush kelbsiz!",
        reply_markup=keyboard
    )

def register_start_handlers(dp: Dispatcher):
    dp.message.register(start_handler, Command("start"))