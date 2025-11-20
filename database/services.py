#Todo: #Todo: If the file exceeds 2-3 services, create a nested package services/
from sqlalchemy.ext.asyncio import AsyncSession

from .repositories import UserRepository


class UserService:
   def __init__(self,session: AsyncSession):
      self.user_repo = UserRepository(session)
   
   async def register(self,user_tg_id:int,name:str,phone_number:str):
      await self.user_repo.create(
         user_tg_id,
         name,
         phone_number
      )
   async def is_exists_user(self,user_tg_id:int) -> bool:
      if await self.user_repo.get_by_tg_id(user_tg_id) is not None:
         return True
      return False