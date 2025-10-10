from src.infrastructure.llm.hf_base_gateway import BaseHuggingFaceGateway


class LLaMAGateway(BaseHuggingFaceGateway):
    def __init__(self, base_url: str):
        super().__init__(
            base_url,
            temperature=0.7,
            top_p=0.9,
            max_tokens=220,
            model_name="tgi",
        )
