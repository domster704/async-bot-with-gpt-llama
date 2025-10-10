from aiogram.fsm.state import State, StatesGroup


class ChatStates(StatesGroup):
    """Класс, описывающий состояния FSM для генерации легенды и общения с LLM

    Атрибуты:
        waiting_for_story_intro (State): Состояние ожидания предыстории от пользователя
        chatting (State): Состояние активного общения с языковой моделью
    """

    waiting_for_story_intro = State()
    chatting = State()
