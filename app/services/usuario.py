# Importaciones relacionadas con los tipos de datos
from datetime import timedelta
from pydantic import EmailStr
# Importacion de framework fastapi
from fastapi import HTTPException
# Importacion relacionada con transmitir sesion de base de datos
from app.services._base import AppService
# Importacion relacionada con funciones de seguridad
from app.security.security import get_password_hash, verify_password,create_access_token
from app.config.config import settings # VARIABLE DE ENTORNO
# Importacion relacionada con CRUD del servicio
from app.crud.usuario import UsuarioCRUD
# Importaciones relacionados con modelos y esquemas
from app.models.usuario_model import Usuario
from app.schemas.usuario import UsuarioCreate, UsuarioInDB
# Funcion de utilidad para todos los servicios
from app.utils.service_result import ServiceResult
from app.utils.exceptions import AppException
# Importamos funcion para enviar correos.
from app.utils.email import enviar_email_nueva_cuenta, enviar_email_restablecer_contraseña, enviar_email_cambiar_email
# Importamos funcion para generar y verificar token
from app.utils.generar_verificar_token_email import generate_password_reset_token, generate_token_commit_user, verify_token_passwordrecovery_and_commit_user, generate_token_cambiar_email,verify_token_cambiar_email

####### Capa de logica de los servicios #######

class UsuarioService(AppService):
    
    #Autenticar un usuario (Posee excepciones personalizadas)
#################################################################################################
    def authenticate(self, email : str, password: str) -> ServiceResult:

        # Intentar buscar por username primero, luego por email
        usuario = UsuarioCRUD(self.session).read_user_by_username(email)
        if not usuario:
            usuario = UsuarioCRUD(self.session).read_user_by_email(email)

        if not usuario:
            return ServiceResult(AppException.Authenticate({
                "Detalle":"Email o contraseña incorrectos"
                }))
        
        elif not verify_password(password, usuario.hashed_password):
            return ServiceResult(AppException.Authenticate({
                "Detalle":"Email o contraseña incorrectos"
                }))
            
        elif not usuario.is_active:
            return ServiceResult(AppException.Authenticate({
                "Detalle":"El usuario no se encuentra activo en el sistema, comuníquese con el administrador o confirme su cuenta vía email"
                }))
        
        access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES) 
        access_token = create_access_token(
            usuario.id
            ,expires_delta = access_token_expires
            ) #Creamos token de autenticacion
        
        token={"access_token": access_token,"token_type": "bearer"}
        
        return ServiceResult(token)
#################################################################################################
    
    #Crear un Usuario (Create o Registrar) (Posee excepciones personalizadas)
#################################################################################################
    def create_user(self, usuario: UsuarioCreate) -> ServiceResult:
        
        username_in_db = UsuarioCRUD(self.session).read_user_by_username(usuario.username)
        email_in_db = UsuarioCRUD(self.session).read_user_by_email(usuario.correo)
        
        if username_in_db or email_in_db:
            return ServiceResult(AppException.CreateUser({
                "Nombre de usuario":usuario.username
                ,"Correo": usuario.correo
                ,"Detalle":"El nombre de usuario o correo ya se encuentra registrado en el sistema"
                }))
            
        hashed_password=get_password_hash(usuario.password)
        usuario_data=UsuarioInDB(**usuario.dict(),hashed_password=hashed_password)
        print(usuario_data)
        db_user = UsuarioCRUD(self.session).create_user(usuario_data)
        
        if not db_user:
            return ServiceResult(AppException.CreateUser({
                "Detalle":"No se pudo crear el usuario"
            }))
            
        commit_token = generate_token_commit_user(subject=db_user.id) # Token de confirmacion para envio email
            
        if usuario.correo: #Envio de email de confirmacion
            enviar_email_nueva_cuenta(
                email_para = usuario.correo
                ,username = usuario.username
                ,password = usuario.password
                ,token=commit_token)
                    
        return ServiceResult(db_user)
#################################################################################################
   
    #Confirmar usuario creado (Posee excepciones personalizadas)
################################################################################################# 
    def commit_user(self, token: str) -> ServiceResult:
        
        user_id = verify_token_passwordrecovery_and_commit_user(token)
        
        if not user_id:
            return ServiceResult(AppException.CreateUser({
                "Detalle":"El token de confirmacion es invalido"
            }))
        
        usuario= UsuarioCRUD(self.session).read_user_by_id(user_id)
        
        if not usuario:
            return ServiceResult(AppException.CreateUser({
                "Detalle":"No se puede encontrar el usuario por su id"
            }))
        
        usuario.is_active=True # Cambiamos el estado a activo para el usuario
        usuario_confirmado = UsuarioCRUD(self.session).commit_user(usuario = usuario)
        
        if not usuario_confirmado:
            return ServiceResult(AppException.CreateUser({
                "Detalle":"No se puede confirmar el usuario"
            }))
        
        mensaje={"Mensaje": f"Cuenta de usuario {usuario_confirmado.username} confirmada"}            
        
        return ServiceResult(mensaje)
#################################################################################################
    
    #Mostrar todos los usuarios con todas las columnas (Read all)
#################################################################################################
    def read_users(self) -> ServiceResult:
        usuarios = UsuarioCRUD(self.session).read_users()
        
        if not usuarios:
            return ServiceResult(AppException.ReadAllUser({
                "Detalle":"No se pudo obtener todos los usuarios"
            }))
            
        return ServiceResult(usuarios)
#################################################################################################
    
    #Mostrar todos los usuarios, pero teniendo en cuenta el osset y limit como parametros de query
#################################################################################################
    def read_usuarios_o_l(self, offset: int, limit: int) -> ServiceResult:
        usuarios = UsuarioCRUD(self.session).read_usuarios_o_l(offset, limit)
        
        if not usuarios:
            return ServiceResult(AppException.ReadAllUser({
                "Detalle":"No se pudo obtener todos los usuarios"
            }))
            
        return ServiceResult(usuarios)
#################################################################################################
    
    #Mostrar solo un usuario de acuerdo a su id (Read by id)
#################################################################################################
    def read_user_by_id(self, user_id: int) -> ServiceResult:
        usuario= UsuarioCRUD(self.session).read_user_by_id(user_id)
        
        if not usuario:
            return ServiceResult(AppException.ReadUserby_id({
                "Identificador": user_id
                ,"Detalle":"El identificador del usuario no se encuentra"
            }))
            
        return ServiceResult(usuario)
#################################################################################################
    
    #Eliminar un usuario (Delete)
#################################################################################################
    def delete_user(self, user_id: int) -> ServiceResult:
        
        usuario = UsuarioCRUD(self.session).read_user_by_id(user_id)
        
        if not usuario:
            return ServiceResult(AppException.DeleteUserby_id({
                "Identificador": user_id
                ,"Detalle":"El identificador del usuario no se encuentra"
            }))
            
        mensaje = UsuarioCRUD(self.session).delete_user(usuario)
        return ServiceResult(mensaje)
#################################################################################################
    
    #Enviar email para restablecer contraseña via email para usuarios no conectados (Posee excepciones personalizadas)
#################################################################################################
    def email_restablecer_contraseña(self, by_email: EmailStr) -> ServiceResult:
        
        usuario = UsuarioCRUD(self.session).read_user_by_email(by_email)
        
        if not usuario:
            return ServiceResult(AppException.PasswordRecovery({
                "Detalle":"No se puede realizar el restablecimiento de contraseña"
            }))
            
        password_reset_token = generate_password_reset_token(subject=usuario.id)
    
        enviar_email_restablecer_contraseña(
            email_para=usuario.correo
            ,username=usuario.username
            ,token=password_reset_token
            )
        
        mensaje = {"Mensaje":"Correo de restablecimiento de contraseña enviado"}
        
        return ServiceResult(mensaje)
#################################################################################################
    
    #Restablecer contraseña via email para usuarios no conectados (Posee excepciones personalizadas)
#################################################################################################
    def restablecer_contraseña(self,token,new_password) -> ServiceResult:
        
        user_id = verify_token_passwordrecovery_and_commit_user(token)
        
        if not user_id:
            return ServiceResult(AppException.ResetPassword({
                "Detalle":"Token invalido"
            }))
        
        usuario= UsuarioCRUD(self.session).read_user_by_id(user_id)
        
        if not usuario:
            return ServiceResult(AppException.ResetPassword({
                "Detalle":"No se puede cambiar la contraseña para el usuario"
            }))
            
        elif not usuario.is_active:
            return ServiceResult(AppException.ResetPassword({
                "Detalle":"No se puede cambiar la contraseña para el usuario inactivo en el sistema"
            }))
        
        hashed_password = get_password_hash(new_password)
        usuario.hashed_password=hashed_password # Cambiamos contraseña
        usuario_reset_password = UsuarioCRUD(self.session).reset_password(usuario = usuario)
        if not usuario_reset_password:
            return ServiceResult(AppException.ResetPassword({
                "Detalle":"No se pudo cambiar la contraseña"
            }))
            
        mensaje ={"Mensaje": f"Contraseña actualizada exitosamente para el usario {usuario_reset_password.username}"}
        
        return ServiceResult(mensaje)
#################################################################################################

    #Cambiar email (No se comunica con capa de crud) (Posee excepciones personalizadas)
#################################################################################################  
    def cambiar_email(self, email: EmailStr, usuario: Usuario) -> ServiceResult:
        
        usuario_in_db = UsuarioCRUD(self.session).read_user_by_email(email)
        
        if usuario_in_db:
            return ServiceResult(AppException.CambiarEmail({
                "Detalle":"No se puede realizar el cambio de email, pues ya se encuentra registrado"
            }))
        
        cambiar_email_token = generate_token_cambiar_email(email=email,id=usuario.id)
    
        enviar_email_cambiar_email(
            email_para=email
            ,username=usuario.username
            ,token=cambiar_email_token
            )
        
        mensaje = {"Mensaje":"Se envio correo electronico de cambio de email, por favor confirmalo"}
        
        return ServiceResult(mensaje)
#################################################################################################

    #Confirmar cambio de email (Posee excepciones personalizadas)
################################################################################################# 
    def commit_email_new(self, token: str) -> ServiceResult:
    
        user_id, user_email= verify_token_cambiar_email(token)
    
        if not user_id or not user_email:
            return ServiceResult(AppException.CambiarEmail({
                "Detalle":"El token es invalido"
            }))
        
        usuario= UsuarioCRUD(self.session).read_user_by_id(user_id)
        
        if not usuario:
            return ServiceResult(AppException.CambiarEmail({
                "Detalle":"No se puede encontrar el usuario por su id"
            }))
        
        usuario.correo=user_email # Actualizamos email
        usuario_commit_email_new = UsuarioCRUD(self.session).commit_email_new(usuario = usuario) 
        
        if not usuario_commit_email_new:
            return ServiceResult(AppException.CambiarEmail({
                "Detalle":"No se pudo actualizar el correo electronico"
            })) 
            
        mensaje = {"Mensaje": f"Email actualizado exitosamente para el usario {usuario_commit_email_new.username}"}       
        
        return ServiceResult(mensaje)
#################################################################################################

    #Actualizar contraseña para usuarios conectados (Posee excepciones personalizadas)
################################################################################################# 
    def cambiar_contraseña(self, contraseña: str, nueva_contraseña: str, usuario: Usuario) -> ServiceResult:
        
        usuario = UsuarioCRUD(self.session).read_user_by_email(usuario.correo)
        
        if not usuario:
            return ServiceResult(AppException.CambiarContraseña({
                "Detalle":"Usuario no encontrado"
                }))
        
        elif not verify_password(contraseña, usuario.hashed_password):
            return ServiceResult(AppException.CambiarContraseña({
                "Detalle":"Contraseña actual incorrecta"
                }))
        
        hashed_password=get_password_hash(nueva_contraseña)
        usuario.hashed_password=hashed_password # Actualizamos contraseña
        usuario_cambiar_contraseña = UsuarioCRUD(self.session).cambiar_contraseña(usuario)
        
        if not usuario_cambiar_contraseña:
            return ServiceResult(AppException.CambiarContraseña({
                "Detalle":"No se pudo cambiar la contraseña"
                }))
            
        mensaje={"Mensaje": f"Contraseña actualizada exitosamente para el usario {usuario_cambiar_contraseña.username}"}
        
        return ServiceResult(mensaje)
#################################################################################################