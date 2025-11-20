from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from .models import User,Appointment,Service


class BaseRepository:
   def __init__(self,session: AsyncSession):
      self.session = session

class UserRepository(BaseRepository):
   async def get_by_tg_id(self,user_tg_id:int):
      stmt = select(User).where(User.user_tg_id==user_tg_id)
      res = await self.session.execute(stmt)
      return res.scalar_one_or_none()
   
   async def create(self,user_tg_id:int,name:str,phone_number:str):
      user = User(
         user_tg_id=user_tg_id,
         name=name,
         phone_number=phone_number
      )
      self.session.add(user)
      await self.session.commit()
      await self.session.refresh(user)

class ServiceRepository(BaseRepository):
   async def get_all(self):
      stmt = select(Service)
      res = await self.session.execute(stmt)
      return res.scalars.all()


class AppointmentRepository(BaseRepository):
   async def get_user_appointments():
      pass
   async def create(self,user_id,service_id,master_id,date,time,status):
      appointment = Appointment(
         user_id=user_id,
         service_id=service_id,
         master_id=master_id,
         date=date,
         time=time,
         status=status
      )
      self.session.add(appointment)
      await self.session.commit()
      await self.session.refresh(appointment)
   async def delete():
      pass
   



