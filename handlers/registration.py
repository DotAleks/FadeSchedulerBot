from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from .states import RegistrationState
from utils import is_empty_message,validate_name,validate_phone_number
from core.exceptions import ValidationError
from database import Database,UserService
from keyboards import get_contact_keyboard

router = Router(name='registration')

@router.message(RegistrationState.name)
async def process_name(message: Message, state: FSMContext):
    if is_empty_message(message):
        await message.answer('Ваше имя не может быть пустым!')
        return

    try:
        await state.update_data(name=validate_name(message.text))
        await state.set_state(RegistrationState.phone_number)
        await message.answer('📞 Отлично! Теперь ваш номер телефона:')

    except ValidationError as error:
        await message.answer(str(error))
# Добавить кнопку получения контакта
@router.message(RegistrationState.phone_number)
async def process_phone_number(message: Message, state: FSMContext,database: Database):
    if is_empty_message(message):
        await message.answer('Ваш номер телефона не может быть пустым!')
        return
    
    try:
        await state.update_data(phone_number=validate_phone_number(message.text))        
        data = await state.get_data()
        async with database.get_session() as session:
            user_service = UserService(session)
            await user_service.register(
                user_tg_id=message.from_user.id,
                name=data['name'],
                phone_number=data['phone_number']
            )
        await state.clear()
        await message.answer('Регистрация завершена!')

    except ValidationError as error:
        await message.answer(str(error))