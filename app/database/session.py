from sqlmodel import SQLModel, create_engine
#Importamos todos los modelos
from app.models import Hero

SQLITE_FILE_NAME = "database_prueba.db"
SQLITE_URL = f"sqlite:///{SQLITE_FILE_NAME}"
ECHO=True

#Motor(Engine) de base de datos: maneja la comunicacion con la base de datos, normalmente solo se tiene un engine para toda la aplicacion y reutilizarlo en todas partes.
###################################################
engine = create_engine(SQLITE_URL, echo=ECHO)

def create_tables_and_db():
    #crear la base de datos sqlite y las tablas
    #Para el caso de postgresql la base de datos no sea crea, solo se establece conexion y se crean las tablas
    #Para el caso de migraciones esta funcion podria cambiar totalmente
    SQLModel.metadata.create_all(engine)

#bloque principal
if __name__ == "__main__":
    print("Creando base de datos y tablas")
    create_tables_and_db()



