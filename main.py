from aiogram import Bot, Dispatcher
import asyncio
from handlers import router

bot = Bot(token='8551607291:AAF20qhEgiQSYLJKAI18yilAQCO9LpIrVhY')
dp = Dispatcher()

async def main():
   await dp.start_polling(bot)
dp.include_router(router)
if __name__ == '__main__':
    asyncio.run(main())