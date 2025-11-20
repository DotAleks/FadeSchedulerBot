from .commands import router as command_router
from .registration import router as registration_router
from .buttons import router as button_router


routers = [
   command_router,
   button_router,
   registration_router
]

__all__=['routers']