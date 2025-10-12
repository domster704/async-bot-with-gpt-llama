import asyncio
from typing import Callable

from huggingface_hub import InferenceClient, InferenceTimeoutError
from requests import HTTPError

from src.domain.entities.message import Message
from src.domain.interfaces.llm import LLMGateway
from src.infrastructure.logging.logger import logger


class BaseHuggingFaceGateway(LLMGateway):
    """Базовый класс для взаимодействия с Hugging Face TGI через InferenceClient.

    Обеспечивает асинхронное выполнение запросов, обработку таймаутов и
    повторные попытки при ошибках сети

    Attributes:
        _client (InferenceClient): Клиент для взаимодействия с Hugging Face Inference API
        _params (dict): Параметры генерации текста (temperature, top_p, max_tokens и т.д.)
        _max_retries (int): Количество повторных попыток при ошибках
    """

    def __init__(
            self,
            base_url: str,
            *,
            temperature: float,
            top_p: float,
            max_tokens: int,
            presence_penalty: float | None = None,
            frequency_penalty: float | None = None,
            model_name: str = "tgi",
            max_retries: int = 2,
    ):
        """Инициализирует базовый шлюз для модели Hugging Face

        Args:
            base_url (str): URL эндпоинта модели Hugging Face
            temperature (float): Температура генерации (контроль креативности)
            top_p (float): Параметр nucleus sampling. Выбирается минимальное множество токенов, суммарная вероятность которых ≥ top_p
            max_tokens (int): Максимальное количество генерируемых токенов
            presence_penalty (float | None, optional): Параметр для штрафа за повторение слов. Штраф за присутствие ранее использованных токенов в тексте
            frequency_penalty (float | None, optional): Параметр для штрафа за повторение слов. Штраф за частоту повторения токенов
            model_name (str, optional): Название модели Text Generation Inference
            max_retries (int, optional): Количество повторных попыток при ошибках
        """
        self._client = InferenceClient(base_url)
        self._params = {
            "model": model_name,
            "temperature": temperature,
            "top_p": top_p,
            "max_tokens": max_tokens,
            "presence_penalty": presence_penalty,
            "frequency_penalty": frequency_penalty,
        }
        self._max_retries = max_retries

    async def chat(self, messages: list[Message]) -> str | None:
        def _sync_call() -> str | None:
            """Выполняет синхронный вызов с повторными попытками"""
            return self._retry_call(
                lambda: self._perform_request(messages),
                max_retries=self._max_retries,
            )

        return await asyncio.to_thread(_sync_call)

    def _perform_request(self, messages: list[Message]) -> str | None:
        """Выполняет запрос к API Hugging Face для получения ответа модели.

        Args:
            messages (list[Message]): История сообщений

        Returns:
            str | None: Ответ модели, если запрос успешен

        Raises:
            InferenceTimeoutError: Если превышено время ожидания ответа модели
            HTTPError: Если произошла HTTP ошибка при обращении к API
        """
        try:
            response = self._client.chat_completion(
                messages=[m.__dict__ for m in messages],
                **self._params,
            )
            return response.choices[0].message.content.strip()

        except (InferenceTimeoutError, HTTPError) as e:
            logger.error(f"BaseHuggingFaceGateway._perform_request", e.__class__, e)
            raise

    def _retry_call(
            self,
            func: Callable[[], str | None],
            *,
            max_retries: int,
    ) -> str | None:
        """Выполняет функцию с автоматическими повторными попытками при ошибках

        Args:
            func (Callable[[], str | None]): Функция, выполняющая сетевой запрос
            max_retries (int): Максимальное количество повторных попыток

        Returns:
            str | None: Результат функции или None, если все попытки неудачны
        """
        last_exception = None
        for attempt in range(1, max_retries + 2):
            try:
                return func()
            except (InferenceTimeoutError, HTTPError) as e:
                logger.warn(f"Попытка {attempt}/{max_retries}")
                last_exception = e
        logger.warn("Все попытки ошибочны:", last_exception)
        return None
