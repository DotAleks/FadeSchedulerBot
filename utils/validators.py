from aiogram.types import Message

#Todo: Add validator class if needed
def is_non_empty_message(message: Message) -> bool:
   '''Check if message contains any content.
    
   Args:
      message: Telegram message object
        
   Returns:
      bool: True if message has content, False otherwise
    '''
   return bool(message)

#Other validator functions