from aiogram import Router
from aiogram.enums import ParseMode
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery

from src.domain.entities.model_type import ModelType
from src.presentation.bot.callbacks.model_callback import ModelChoiceCallback
from src.presentation.bot.states.chat_ import ChatStates

model_router = Router()


@model_router.callback_query(ModelChoiceCallback.filter())
async def handle_model_choice(
    callback: CallbackQuery, callback_data: ModelChoiceCallback, state: FSMContext
):
    """Обрабатывает выбор языковой модели пользователем.

    После того как пользователь нажимает на кнопку выбора модели (LLaMA или Qwen),
    функция сохраняет выбранную модель в состоянии FSM и запрашивает у пользователя
    ввод предыстории легенды
    """
    model_name: ModelType = callback_data.name
    await state.update_data(selected_model=model_name)
    await state.update_data(messages=None)

    await callback.message.edit_text(
        f"Модель выбрана: <b>{callback_data.description}</b>\n\n"
        f"🖊 ‍Теперь напиши предысторию своей легенды на английском:",
        parse_mode=ParseMode.HTML,
    )

    await state.set_state(ChatStates.waiting_for_story_intro)
    await callback.answer()
