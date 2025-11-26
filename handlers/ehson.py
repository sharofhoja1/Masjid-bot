from aiogram import types, Dispatcher
from keyboards.default import ehson

async def ehson_menu(message: types.Message):
    await message.answer("Masjidga ehson💳", reply_markup=ehson)

def register_ehson_menu_handlers(dp: Dispatcher):
    dp.message.register(ehson_menu, lambda msg: msg.text == "Masjidga ehson💳")
