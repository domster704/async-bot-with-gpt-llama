import sys
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT_PATH = Path(sys.path[1])


class Settings(BaseSettings):
    bot_token: str
    hf_token: str
    llm_model_1: str = "meta-llama/Llama-2-7b-chat-hf"
    llm_model_2: str = "ai-forever/rugpt3medium_based_on_gpt2"

    model_config = SettingsConfigDict(
        env_file=ROOT_PATH / ".env",
        env_file_encoding="utf-8",
        env_prefix="",
        env_nested_delimiter="_",
    )


settings = Settings()
