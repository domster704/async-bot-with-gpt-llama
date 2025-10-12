from src.infrastructure.llm.hf_base_gateway import BaseHuggingFaceGateway


class QwenGateway(BaseHuggingFaceGateway):
    """Класс-шлюз для работы с моделью Qwen через API Hugging Face.

    Наследует базовую функциональность от BaseHuggingFaceGateway и
    задаёт параметры генерации, оптимальные для модели Qwen.
    """

    def __init__(self, base_url: str):
        super().__init__(
            base_url,
            temperature=0.7,
            top_p=0.85,
            max_tokens=100,
            model_name="tgi",
            presence_penalty=0.6,
            frequency_penalty=0.8,
        )
