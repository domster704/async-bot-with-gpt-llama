from io import BytesIO

from aiogram import Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, BufferedInputFile

from src.application.services.export_service import ExportService

export_router = Router()

export_service = ExportService()


@export_router.message(Command("export"))
async def export_dialog(message: Message, state: FSMContext) -> None:
    """Экспортирует историю диалога в JSON и отправляет пользователю."""
    data = await state.get_data()
    messages = data.get("messages")

    if not messages or isinstance(messages, list) and len(messages) == 0:
        await message.answer(
            "❌ Нет истории для экспорта. Начни новую историю командой `/start`"
        )
        return None

    tg_user_id: int = message.from_user.id
    result: tuple[str, BytesIO] | None = await export_service.export_messages(
        tg_user_id, messages
    )

    if result is None:
        await message.answer("⚠️ Ошибка при экспорте истории")
        return None

    file_name, buffer = result
    file = BufferedInputFile(buffer.read(), filename=file_name)

    await message.answer_document(file, caption="Вот твоя история в формате JSON")
    return None
