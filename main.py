from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import DatabaseConnection
from contextlib import asynccontextmanager

origenes_permitidos = [
    "http://127.0.0.1:5500",
    "http://localhost:5500",
    "http://127.0.0.1:3000",
    "http://localhost:3000",
    "null",
    ] # Permite que funcione correctamente el frontend.

instance = DatabaseConnection()

@asynccontextmanager
async def lifespan(app:FastAPI):

    


    instance.initialize_data_base()
    yield

     
def get_database_cursor():
     # Proporciona un cursor de base de datos y cierra la conexion cada vez que finaliza una tarea.

    connection = instance.get_connection()
    cursor = connection.cursor()
    try:
        yield cursor
    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None:    
            connection.close()

app = FastAPI(lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
     allow_origins=origenes_permitidos,
     allow_credentials=True,
     allow_methods=["*"],
     allow_headers=["*"],
    ) # Permite que el frontend le haga solicitudes a la API

