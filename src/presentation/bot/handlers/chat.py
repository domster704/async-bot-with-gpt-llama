from aiogram import Router, types
from aiogram.fsm.context import FSMContext

from src.application.services.chat import ChatService
from src.domain.entities.message import Message
from src.presentation.bot.states.chat_ import ChatStates

chat_router = Router()


@chat_router.message(ChatStates.chatting)
async def chat_handler(message: types.Message, state: FSMContext, chat_service_llama: ChatService):
    history = await state.get_data()
    messages: list[Message] = history.get("messages", [])

    reply = await chat_service_llama.handle_user_message(messages, message.text)

    await state.update_data(messages=messages)

    if reply is None:
        await message.answer("Your message is too long or empty.")
    else:
        await message.answer(reply)
        await message.answer("❓What's next?")
