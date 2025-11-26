from aiogram import types, Dispatcher

async def send_phones(message: types.Message):
    await message.answer("Murojat uchun: +998(90)373-90-68")

def register_phone_handlers(dp: Dispatcher):
    dp.message.register(send_phones, lambda msg: msg.text == "Aloqa☎️")
