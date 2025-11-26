from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text = "Namoz vaqtlari🧎"),KeyboardButton(text = "Asma-ul-Husna")],
        [KeyboardButton(text = "Aloqa☎️")],
        [KeyboardButton(text = "Masjidga ehson💳"),KeyboardButton(text = "Asosiy kanal👥")]
    ],resize_keyboard=True
)


ehson = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text = "Payme💳"),KeyboardButton(text = "Click💳")],
        [KeyboardButton(text = "Alif💳"),KeyboardButton(text = "Uzcard💳")],
        [KeyboardButton(text = "Visa💳"),KeyboardButton(text = "Paynet💳")],
        [KeyboardButton(text = "Orqaga🔙")]
    ],resize_keyboard=True
)