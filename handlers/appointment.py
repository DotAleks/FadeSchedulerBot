from aiogram import Router
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from .states import AppointmentState

router = Router('appointment')

@router.message(AppointmentState.service)
async def process_service(message: Message,state:FSMContext):pass

@router.message(AppointmentState.master)
async def process_master(message: Message,state:FSMContext):pass

@router.message(AppointmentState.date)
async def process_date(message: Message,state:FSMContext):pass

@router.message(AppointmentState.time)
async def process_time(message: Message,state:FSMContext):pass

@router.message(AppointmentState.confirm)
async def process_confirm(message: Message,state:FSMContext):pass
# После бд