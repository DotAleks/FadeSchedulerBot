from aiogram import Bot,Dispatcher
import asyncio
from config import Config
from database import Database
from handlers import routers


async def main():
   try:
      config = Config()

      database = Database(config.DB_URL)
      await database.create_all_tables()

      bot = Bot(config.BOT_TOKEN)
      dp = Dispatcher()

      dp["database"] = database

      dp.include_routers(*routers)
      
      await dp.start_polling(bot)
   except Exception:
      # bot.session.close() - добавить логику try-cacth для завершения бота коректно
      pass
   finally:
      await bot.session.close()


if __name__ == '__main__':
   asyncio.run(main())