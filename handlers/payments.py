from aiogram import types, Dispatcher

async def payme(message: types.Message):
    await message.answer("https://payme.uz/fallback/merchant/?id=657fe2d27aff6eaacc087ca6")

async def click(message: types.Message):
    await message.answer("https://indoor.click.uz/pay?id=051477&t=0")

async def alif(message: types.Message):
    await message.answer("https://alifmobi.page.link/payByQrNasiya?code=0002010102113120000439204208NA2234966216030453610704443263049e07")

async def uzcard(message: types.Message):
    await message.answer("""
💳 Uzcard: 5614 6805 7517 1133
💳 Uzcard: 5614 6819 1542 9520
Сидиков Усмонжон
""")

async def visa(message: types.Message):
    await message.answer("""
💳 Visa: 4790 9122 1157 2989
Сидиков Усмонжон
""")

async def paynet(message: types.Message):
    await message.answer("https://app.paynet.uz/?m=36036")

def register_payment_handlers(dp: Dispatcher):
    dp.message.register(payme, lambda m: m.text == "Payme💳")
    dp.message.register(click, lambda m: m.text == "Click💳")
    dp.message.register(alif, lambda m: m.text == "Alif💳")
    dp.message.register(uzcard, lambda m: m.text == "Uzcard💳")
    dp.message.register(visa, lambda m: m.text == "Visa💳")
    dp.message.register(paynet, lambda m: m.text == "Paynet💳")
