from dotenv import load_dotenv
from os import getenv
from typing import Final
#Todo: If the number of environment variables increases to more than 10, rewrite to pydantic-settings

class Config:
   """Application configuration manager."""
   def __init__(self):
      load_dotenv()

      #Bot enviroment  
      self.BOT_TOKEN = self._get_required('BOT_TOKEN')

      #Database enviroment
      self.DB_DRIVER = self._get_required('DB_DRIVER')
      self.DB_HOST = getenv('DB_HOST', 'localhost')
      self.DB_PORT = int(getenv('DB_PORT', '5432'))
      self.DB_NAME = getenv('DB_NAME', 'bot_db')
      self.DB_USER = getenv('DB_USER', 'postgres')
      self.DB_PASSWD = getenv('DB_PASSWD', '')
      self.DB_ECHO = getenv('DB_ECHO', 'false').lower() == 'true'
      self.DB_URL = f"{self.DB_DRIVER}://{self.DB_USER}:{self.DB_PASSWD}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"

   def _get_required(self, var_name: str) -> str:
      """Get required environment variable with validation."""
      value = getenv(var_name)
      if not value or not value.strip():
          raise ValueError(f"Required environment variable {var_name} is empty or not set")
      return value.strip()