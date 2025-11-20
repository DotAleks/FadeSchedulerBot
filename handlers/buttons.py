from aiogram import Router, F
from aiogram.types import Message
from .states import RegistrationState
from aiogram.fsm.context import FSMContext
from database import Database,UserService
router = Router(name='button')

#TODO: Сделать настоящие ссылки
CONTACT_MESSAGE='''
💈 Наши контакты

Где нас найти, чтобы сделать идеальный фейд?

➤ Метро: Центральная
➤ Адрес: ул. Стриженная, 15
➤ Режим: Ежедневно с 10:00 до 22:00
➤ Тел: +7 (999) 123-45-67

Подписывайтесь за крутым контентом:
[📸 Инстаграм] | [📢 Телеграм]
'''

@router.message(F.text=='Записаться')
async def button_appointment(message: Message,state: FSMContext,database: Database):
   async with database.get_session() as session:
      user_service = UserService(session)
      if not await user_service.is_exists_user(message.from_user.id):
         await state.set_state(RegistrationState.name)
         await message.answer('Пожалуйста, введите ваше имя')
         return
      await message.answer('Записаться')
   

@router.message(F.text=='Контакты')
async def button_contact(message: Message):
   await message.answer(CONTACT_MESSAGE)

@router.message(F.text == 'Мои записи')
async def button_my_appointments(message: Message,state:FSMContext,database: Database):
   async with database.get_session() as session:
      user_service = UserService(session)
      if not await user_service.is_exists_user(message.from_user.id):
         await state.set_state(RegistrationState.name)
         await message.answer('Пожалуйства, введите ваше имя')
         return
      await message.answer('Мои записи')
@router.message(F.text=='Цены')
async def button_price(message: Message):
   await message.answer('Цены')
   #После бд