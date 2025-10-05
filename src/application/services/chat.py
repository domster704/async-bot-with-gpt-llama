from src.application.interfaces.llm_gateway import LLMGateway


class ChatService:
    def __init__(self, llm_gateway: LLMGateway):
        self._llm = llm_gateway

    async def handle_user_message(self, text: str) -> str:
        return await self._llm.generate(text)
