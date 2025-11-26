from aiogram import types, Dispatcher

async def send_channel(message: types.Message):
    await message.answer("Masjidning rasmiy kanali:\nhttps://t.me/hasan_ibn_sobit_masjidi")

def register_info_handlers(dp: Dispatcher):
    dp.message.register(send_channel, lambda msg: msg.text == "Asosiy kanal👥")
