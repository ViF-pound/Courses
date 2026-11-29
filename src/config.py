from pathlib import Path
from pydantic import BaseModel, ConfigDict
from pydantic_settings import BaseSettings


class EnvData(BaseSettings):

    DB_URL_ASYNC: str

    model_config = ConfigDict(
        env_file='.env',
        extra='allow'
    )


class Settings(BaseModel):

    env_data: EnvData = EnvData()


config = Settings()