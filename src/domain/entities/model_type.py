from enum import StrEnum


class ModelType(StrEnum):
    """Перечисление доступных типов моделей для генерации текста.

    Attributes:
        LLaMA (str): Модель семейства LLaMA (например, Llama-3.2-1B-Instruct)
        Qwen (str): Модель семейства Qwen (например, Qwen2.5-1.5B-Instruct)
    """

    LLaMA = "llama"
    Qwen = "qwen"
