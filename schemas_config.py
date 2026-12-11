from pydantic import BaseModel, Field

class Config(BaseModel):
    # Modela que valores debe recibir config.py

    PASSWORD_POSTGRES: str = Field(..., min_length=1,pattern=r"^(?!\s*$)(?!contraseña-de-base-de-datos$).+$")
    HOST: str = Field(..., min_length=1)
    PORT: int = Field(...,ge=1024, le=65535)
    DATABASE_NAME: str = Field(..., min_length=1, pattern=r"^(?!\s*$)(?!nombre-de-base-de-datos$).+$")
    USER: str = Field(..., min_length=1, pattern=r"^(?!\s*$)(?!nombre-de-usuario$).+$")
