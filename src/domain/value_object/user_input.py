from dataclasses import dataclass

TEXT_MAX_LENGTH: int = 300
"""int: Максимально допустимая длина текста пользовательского ввода"""


@dataclass(frozen=True)
class TextValueObject:
    """Value-объект, представляющий текстовое значение с валидацией

    Attributes:
        value (str): Строка текста, введённая пользователем

    Raises:
        ValueError: Если текст пустой или превышает допустимую длину
    """

    value: str

    def __post_init__(self):
        """Проводит проверку корректности значения после инициализации объекта

        Raises:
            ValueError: Если текст пустой или превышает максимальную длину
        """
        if not self.value or not self.value.strip():
            raise ValueError("Текст не может быть пустым")

        if len(self.value) > TEXT_MAX_LENGTH:
            raise ValueError(f"Текст не может быть длиннее {TEXT_MAX_LENGTH} символов")


@dataclass(frozen=True, slots=True)
class UserInput:
    """Value-объект, инкапсулирующий пользовательский ввод

    Attributes:
        text (TextValueObject): Объект, содержащий утверждённый текст пользователя
    """

    text: TextValueObject
