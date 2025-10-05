import httpx

from src.application.interfaces.llm_gateway import LLMGateway


class HuggingFaceGateway(LLMGateway):
    def __init__(self, hf_token: str, model_name: str):
        self._token = hf_token
        self._model = model_name
        self._client = httpx.AsyncClient(
            headers={"Authorization": f"Bearer {self._token}"}
        )

    async def generate(self, prompt: str) -> str:
        resp = await self._client.post(
            f"https://api-inference.huggingface.co/models/{self._model}",
            json={"inputs": prompt}
        )
        resp.raise_for_status()
        return resp.json()[0]["generated_text"]
