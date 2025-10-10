import pytest

from src.domain.value_object.user_input import TextValueObject, UserInput, TEXT_MAX_LENGTH


def test_valid_text_value_object():
    text = "123"
    obj = TextValueObject(value=text)
    assert obj.value == text


@pytest.mark.parametrize("invalid", ["", "   ", None])
def test_invalid_text_value_object_empty(invalid):
    with pytest.raises(ValueError):
        TextValueObject(value=invalid)


def test_invalid_text_value_object_too_long():
    long_text = "a" * (TEXT_MAX_LENGTH + 1)
    with pytest.raises(ValueError):
        TextValueObject(value=long_text)


def test_user_input_wraps_text():
    tv = TextValueObject("1234")
    user_input = UserInput(text=tv)
    assert user_input.text == tv
