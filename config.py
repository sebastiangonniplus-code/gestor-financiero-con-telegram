import os
from dotenv import load_dotenv
from schemas_config import Config

load_dotenv() #Cargo el archivo .env

postgres_config = Config(
PASSWORD_POSTGRES= os.getenv("PASSWORD_POSTGRES","contraseña-de-base-de-datos"),
HOST= os.getenv("HOST","localhost"),
PORT= os.getenv("PORT","5432"),
DATABASE_NAME= os.getenv("DATABASE_NAME","nombre-de-base-de-datos"),
USER= os.getenv("USER","nombre-de-usuario")
)

