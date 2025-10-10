from dataclasses import dataclass

TEXT_MAX_LENGTH = 300


@dataclass(frozen=True)
class TextValueObject:
    value: str

    def __post_init__(self):
        if not self.value or not self.value.strip():
            raise ValueError("Текст не может быть пустым")

        if len(self.value) > TEXT_MAX_LENGTH:
            raise ValueError(
                f"Текст не может быть длиннее {TEXT_MAX_LENGTH} символов"
            )


@dataclass(frozen=True, slots=True)
class UserInput:
    text: TextValueObject
