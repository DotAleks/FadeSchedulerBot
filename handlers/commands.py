from aiogram import Router
from aiogram.filters import CommandStart,Command
from aiogram.types import Message

from keyboards import get_main_menu_kb


WELCOME_MESSAGE_FOR_NEW_USER = '''
✂️ Добро пожаловать в FadeSchedulerBot!

✂️ Ваш персональный помощник для записи в барбершоп. С моей помощью вы легко:
• Выберете удобную дату и время
• Подберете нужную услугу и мастера
• Будете в курсе всех ваших визитов

👇 Выберите действие:
'''

router = Router(name='commands')


@router.message(CommandStart())
async def command_start_handler(message: Message):
   await message.answer(WELCOME_MESSAGE_FOR_NEW_USER,reply_markup=get_main_menu_kb())

@router.message(Command('help'))
async def command_help_handler(message: Message):
   pass

