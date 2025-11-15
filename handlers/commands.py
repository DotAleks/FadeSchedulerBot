from aiogram import Router
from aiogram.filters import CommandStart,Command
from aiogram.types import Message

router = Router('commands')

@router.message(CommandStart())
async def command_start_handler(message: Message):
   pass

@router.message(Command('help'))
async def command_help_handler(message: Message):
   pass

#Other command handlers