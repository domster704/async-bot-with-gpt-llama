from src.infrastructure.llm.hf_base_gateway import BaseHuggingFaceGateway


class LLaMAGateway(BaseHuggingFaceGateway):
    """Класс-шлюз для работы с моделью LLaMA через API Hugging Face.

    Наследует базовую функциональность от BaseHuggingFaceGateway и
    задаёт параметры генерации, оптимальные для модели LLaMA.
    """

    def __init__(self, base_url: str):
        super().__init__(
            base_url,
            temperature=0.7,
            top_p=0.9,
            max_tokens=230,
            model_name="tgi",
        )
