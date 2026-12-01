from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_prefix="LEGACYLIFT_", extra="ignore")

    model: str = "claude-sonnet-4-5"
    max_iterations: int = 15
    budget_usd: float = 2.0
    workdir: Path = Path(".legacylift")
    sandbox_image: str = "legacylift/sandbox:latest"
    build_timeout_sec: int = 600


settings = Settings()
