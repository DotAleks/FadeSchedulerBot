from aiogram.types import Message

from core import ValidationError
#Todo: Add validator class if needed
def is_empty_message(message: Message) -> bool:
   '''Check if message contains any content.
    
   Args:
      message: Telegram message object
        
   Returns:
      bool: True if message has content, False otherwise
   '''
   return not bool(message.text)

def validate_name(name: str):
    name = name.strip()
    
    if len(name) < 2:
      raise ValidationError('Имя должно быть не короче 2 символов')
    
    if len(name) > 50:
      raise ValidationError('Имя не может быть больше 50 символов')
        
    if any(char.isdigit() for char in name):
      raise ValidationError('Имя не может содержать цифр')
    
    if not all(c.isalpha() or c.isspace() or c in "-'." for c in name):
      raise ValidationError('Имя должно содержать только буквы, пробелы и дефисы')
    return name

def validate_phone_number(phone_number: str) -> str:
  phone_number = phone_number.replace(' ', '')
  
  if phone_number.startswith('+7'):
    digits = phone_number[2:]
  elif phone_number.startswith('8'):
    digits = phone_number[1:]
  else:
    raise ValidationError('Номер должен начинаться с +7 или 8')
  
  if not digits.isdigit():
    raise ValidationError('Номер должен содержать только цифры')
  
  if len(digits) != 10:
    raise ValidationError('Номер должен содержать 11 цифр')
  
  return '+7' + digits
