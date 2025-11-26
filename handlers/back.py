from aiogram import types, Dispatcher
from keyboards.default import keyboard

async def back(message: types.Message):
    await message.answer("Orqaga🔙", reply_markup=keyboard)

def register_back_handlers(dp: Dispatcher):
    dp.message.register(back, lambda msg: msg.text == "Orqaga🔙")