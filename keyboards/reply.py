from aiogram.types import ReplyKeyboardMarkup
from aiogram.utils.keyboard import ReplyKeyboardBuilder

builder = ReplyKeyboardBuilder()
def get_main_menu_kb() -> ReplyKeyboardMarkup:
   builder.button(text='Записаться')
   builder.button(text='Контакты')
   builder.button(text='Мои записи')
   builder.button(text='Цены')
   builder.adjust(2,2)
   return builder.as_markup(resize_keyboard=True)

from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def get_contact_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📞 Поделиться номером", request_contact=True)]
        ],
        resize_keyboard=True,  # ✅ Кнопки подстраиваются под экран
        one_time_keyboard=True  # ✅ Скрыть клавиатуру после нажатия
    )