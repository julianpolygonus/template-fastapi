# Importaciones relacionadas con los tipos de datos
from typing import Optional
from pydantic import EmailStr
# Importaciones relacionados son orm sqlmodel y sqlalchemy
from sqlmodel import select
# Importacion relacionada con transmitir sesion de base de datos
from app.services._base import AppCRUD
# Importaciones relacionados con modelos y esquemas
from app.models.usuario_model import Usuario
from app.schemas.usuario import UsuarioInDB

####### Capa de acceso a base de datos #######
#Al crear funciones que solo se dedican a interactuar con la base de datos (obtener un usuario o un elemento) independientemente de su función de operación de ruta , puede reutilizarlas más fácilmente en varias partes y también agregar pruebas unitarias para ellas.
class UsuarioCRUD(AppCRUD):
    
    #Crear o registrar un usuario (Create o Registrar)
#################################################################################################
    def create_user(self, usuario: UsuarioInDB) -> Optional[Usuario]:
        db_user = Usuario.from_orm(usuario)
        self.session.add(db_user)
        self.session.commit()
        self.session.refresh(db_user)
        return db_user
#################################################################################################

    #Confirmar usuario (Funcion repetida) (Se debe revisar, pues es similar a una actualizacion)
#################################################################################################
    def commit_user(self, usuario: Usuario) -> Usuario:
        self.session.add(usuario)
        self.session.commit()
        self.session.refresh(usuario)
        return usuario
#################################################################################################

    #Confirmar cambio email (Funcion repetida) (Se debe revisar, pues es similar a una actualizacion)
#################################################################################################
    def commit_email_new(self, usuario: Usuario) -> Usuario:
        self.session.add(usuario)
        self.session.commit()
        self.session.refresh(usuario)
        return usuario
#################################################################################################

    #Reset contraseña via email para usuarios no conectados (Funcion repetida) (Se debe revisar, pues es similar a una actualizacion)
#################################################################################################
    def reset_password(self, usuario: Usuario) -> Usuario:
        self.session.add(usuario)
        self.session.commit()
        self.session.refresh(usuario)
        return usuario
#################################################################################################

    #Actualizar contraseña para usuarios conectados (Funcion repetida) (Se debe revisar, pues es similar a una actualizacion)
#################################################################################################
    def cambiar_contraseña(self, usuario: Usuario) -> Usuario:
        self.session.add(usuario)
        self.session.commit()
        self.session.refresh(usuario)
        return usuario
#################################################################################################

    #Mostrar solo un usuario de acuerdo a su id (Read by id)
#################################################################################################
    def read_user_by_id(self, user_id: int) -> Optional[Usuario]:
        # Seleccionamos el usuario que queremos mostrar
        usuario = self.session.get(Usuario, user_id)
        return usuario
#################################################################################################
    
    #Mostrar solo un usuario de acuerdo a su email (Read by email)
#################################################################################################
    def read_user_by_email(self, by_email: EmailStr) -> Optional[Usuario]:
        # Seleccionamos el usuario que queremos mostrar
        statement = select(Usuario).where(Usuario.correo == by_email)
        usuario = self.session.exec(statement).first()
        return usuario
#################################################################################################
   
    #Mostrar solo un usuario de acuerdo a su username (Read by username)
#################################################################################################
    def read_user_by_username(self, username: str) -> Optional[Usuario]:
        # Seleccionamos el usuario que queremos mostrar
        statement = select(Usuario).where(Usuario.username == username)
        usuario = self.session.exec(statement).first()
        return usuario
#################################################################################################
   
    #Mostrar todos los usuarios, con todas las columnas (Read all)
#################################################################################################
    def read_users(self) -> Usuario:
        usuarios = self.session.exec(select(Usuario)).all()
        return usuarios
#################################################################################################
    
    #Mostrar todos los usuarios, pero teniendo en cuenta el osset y limit como parametros de query
#################################################################################################
    def read_usuarios_o_l(self, offset: int, limit: int) -> Usuario:
        usuarios = self.session.exec(select(Usuario).offset(offset).limit(limit)).all()
        return usuarios
#################################################################################################

    #Eliminar un usuario (Delete by id)
#################################################################################################
    def delete_user(self, usuario: Usuario) -> dict:
        self.session.delete(usuario)
        self.session.commit()
        return {"Usuario eliminado con exito": usuario.username}
#################################################################################################
    
   
        
        