from aiogram import Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from src.application.services.chat import ChatService
from src.domain.entities.message import Message as MessageEntity
from src.presentation.bot.states.chat_ import ChatStates

start_router = Router()


@start_router.message(Command("start"))
async def start_story(message: Message, state: FSMContext, chat_service_llama: ChatService):
    """
    Первый шаг — бот просит ввести предысторию.
    """
    await message.answer("🖊 Write the backstory of your legend:")
    await state.set_state(ChatStates.waiting_for_story_intro)


@start_router.message(ChatStates.waiting_for_story_intro)
async def handle_story_intro(
        message: Message,
        state: FSMContext,
        chat_service_llama: ChatService
):
    """
    Второй шаг — пользователь вводит предысторию, и мы запускаем легенду.
    """
    story_intro = message.text

    history: list[MessageEntity] = await chat_service_llama.start_story(story_intro)
    await state.update_data(messages=history)
    await state.set_state(ChatStates.chatting)

    await message.answer("⭐️ The story begins... What do you want to do next?")
