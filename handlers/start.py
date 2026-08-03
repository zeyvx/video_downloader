from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message
from config import welcome_text

router = Router()

@router.message(CommandStart())
async def start(message: Message):
    await message.answer(welcome_text, parse_mode='HTML')
    