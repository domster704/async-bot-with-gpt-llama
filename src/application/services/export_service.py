import json
from datetime import datetime
from io import BytesIO

from src.domain.entities.message import Message
from src.infrastructure.logging.logger import logger


class ExportService:
    """Сервис для экспорта истории диалога в JSON (в памяти)"""

    async def export_messages(
        self, user_id: int, messages: list[Message]
    ) -> tuple[str, BytesIO] | None:
        """Возвращает JSON-файл с историей диалога в виде байтового потока

        Args:
            user_id (int): ID пользователя Telegram
            messages (list[Message]): История сообщений

        Returns:
            tuple[str, BytesIO] | None: Имя файла и поток данных, если успешно
        """
        if not messages:
            logger.warning(f"Попытка экспорта пустой истории (user_id={user_id})")
            return None

        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        file_name = f"dialog_{user_id}_{timestamp}.json"

        try:
            json_data = json.dumps(
                [m.__dict__ for m in messages],
                ensure_ascii=False,
                indent=2,
            )

            buffer = BytesIO(json_data.encode("utf-8"))
            buffer.name = file_name
            logger.info(
                f"Экспорт истории пользователя {user_id} в память ({len(messages)} сообщений)"
            )
            return file_name, buffer
        except Exception as e:
            logger.error(
                f"Ошибка при экспорте истории пользователя {user_id}: {e}",
                exc_info=True,
            )
            return None
