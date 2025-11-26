import asyncio
import os
from aiogram import Bot, Dispatcher
from dotenv import load_dotenv

from handlers.start import register_start_handlers
from handlers.namoz import register_namoz_handlers
from handlers.asma import register_asma_handlers
from handlers.info import register_info_handlers
from handlers.phones import register_phone_handlers
from handlers.ehson import register_ehson_menu_handlers
from handlers.payments import register_payment_handlers
from handlers.back import register_back_handlers

load_dotenv()

BOT_TOKEN = os.getenv("TOKEN")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


def register_all_handlers(dp: Dispatcher):
    register_start_handlers(dp)
    register_namoz_handlers(dp)
    register_asma_handlers(dp)
    register_info_handlers(dp)
    register_phone_handlers(dp)
    register_ehson_menu_handlers(dp)
    register_payment_handlers(dp)
    register_back_handlers(dp)


async def main():
    print("Bot ishga tushmoqda...")

    register_all_handlers(dp)

    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())
