from aiogram.fsm.context import FSMContext

from src.application.services.chat import ChatService
from src.domain.entities.model_type import ModelType
from src.presentation.bot.middleware.di_middleware import DependencyInjectionChatService
from src.presentation.bot.middleware.exceptions import (
    DependencyInjectionChatServiceNoFoundError,
)


async def get_chat_service(
        state: FSMContext, chat_service: DependencyInjectionChatService
) -> ChatService:
    """Извлекает экземпляр ChatService, соответствующий выбранной пользователем модели

    Используется для получения правильного сервиса взаимодействия с LLM
    (например, LLaMA или Qwen) на основе данных, сохранённых в FSM

    Args:
        state (FSMContext): Контекст FSM, содержащий данные диалога, включая
            выбранную пользователем модель (`selected_model`)
        chat_service (DependencyInjectionChatService): Контейнер зависимостей,
            предоставляющий доступ к зарегистрированным экземплярам ChatService

    Returns:
        ChatService: Экземпляр сервиса, связанный с выбранной моделью.

    Raises:
        DependencyInjectionChatServiceNoFoundError: Если для указанной модели
            не найден зарегистрированный ChatService
        ValueError: Если модель не выбрана или указано недопустимое значение
    """

    data = await state.get_data()
    selected_model = data.get("selected_model")

    if not selected_model:
        raise ValueError("Не выбрана модель для генерации. Повторите команду /start.")

    try:
        model_type = ModelType(selected_model)
        service = chat_service.get(model_type)
        return service
    except DependencyInjectionChatServiceNoFoundError:
        raise
