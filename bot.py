from aiogram import Dispatcher, Bot
import asyncio
from config import BOT_TOKEN
from handlers.start import router as start_router
from handlers.download import router as download_router

dp = Dispatcher()

dp.include_router(start_router)
dp.include_router(download_router)

async def main():
    bot = Bot(token=BOT_TOKEN)
    print('Start')
    await dp.start_polling(bot)

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('Stop')