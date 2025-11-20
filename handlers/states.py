from aiogram.fsm.state import State,StatesGroup

class RegistrationState(StatesGroup):
   name = State()
   phone_number = State()

class AppointmentState(StatesGroup):
   service = State()
   master = State()
   date = State()
   time = State()
   confirm = State()