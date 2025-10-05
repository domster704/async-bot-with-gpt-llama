from aiogram import Router, types

from src.application.services.chat import ChatService

router = Router()


@router.message()
async def chat(message: types.Message, chat_service: ChatService):
    response = await chat_service.handle_user_message(message.text)
    await message.answer(response)
