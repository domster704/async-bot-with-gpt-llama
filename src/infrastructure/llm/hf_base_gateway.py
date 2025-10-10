import asyncio

from huggingface_hub import InferenceClient, InferenceTimeoutError
from requests import HTTPError

from src.domain.entities.message import Message
from src.domain.interfaces.llm import LLMGateway


class BaseHuggingFaceGateway(LLMGateway):
    """
    Базовый класс для взаимодействия с Hugging Face Text Generation Inference (TGI)
    через InferenceClient
    """

    def __init__(
            self,
            base_url: str,
            *,
            temperature: float,
            top_p: float,
            max_tokens: int,
            model_name: str = "tgi",
    ):
        self._client = InferenceClient(base_url)
        self._params = {
            "model": model_name,
            "temperature": temperature,
            "top_p": top_p,
            "max_tokens": max_tokens,
        }

    async def chat(self, messages: list[Message]) -> str | None:
        def _sync_call() -> str | None:
            try:
                response = self._client.chat_completion(
                    messages=[m.__dict__ for m in messages],
                    **self._params,
                )
                return response.choices[0].message["content"].strip()
            except InferenceTimeoutError as e:
                print("BaseHuggingFaceGateway.chat", e.__class__, e)
                return None
            except HTTPError as e:
                print("BaseHuggingFaceGateway.chat", e.__class__, e)
                return None

        return await asyncio.to_thread(_sync_call)
