from collections.abc import Generator
from sqlmodel import Session
# Importamos motor de base de datos
from app.database.session import engine
# Importamos dependencia de FastAPI para la seguridad
from fastapi.security import OAuth2PasswordBearer
from fastapi.security import APIKeyCookie # ¿?
# Importamos modulos de FastAPI
from fastapi import Depends, HTTPException, status
# Importamos JWT
from jose import jwt, JWTError
# Importamos excepcion de pydantic
from pydantic import ValidationError
# Importaciones relacionados con modelos y esquemas
from app.schemas.token import TokenPayload # esquema
# Importamos modelo de base de datos
from app.models.usuario_model import Usuario
# Importamos VARIABLES DE ENTORNO
from app.config.config import settings #VARIABLES DE ENTORNO
# Importamos servicios de Usuario
from app.services.usuario import UsuarioService
from app.utils.service_result import handle_result

# Dependencia de base de datos
#################################################################################################
def get_session() -> Generator[Session,None, None]:
    with Session(engine) as session:
        yield session
#################################################################################################

# Dependencia de token con cookie para la seguridad
#################################################################################################
cookie_sec = APIKeyCookie(name="session")
#################################################################################################

# Dependencia de token para usuario autenticado con cookie
#################################################################################################
def get_current_user_cookie(
    session: Session = Depends(get_session)
    ,sec_cookie: str = Depends(cookie_sec)
    ) -> Usuario:

    try:
        payload  = jwt.decode(sec_cookie, settings.SECRET_KEY, algorithms = [settings.ALGORITHM])
        token_data = TokenPayload(**payload)
    
    except (JWTError, ValidationError):
        raise HTTPException(
            status_code = status.HTTP_401_UNAUTHORIZED
            ,detail = "No se puede validar las credenciales"
            ,headers = {"WWW-Authenticate": "Bearer"}
            )

    usuario = UsuarioService(session).read_user_by_id(token_data.sub)
    
    if usuario is None:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND
            ,detail = "Usuario no encontrado"
            )
        
    # Podemos tener una redireccion de pagina en caso de no estar autenticado

    return handle_result(usuario)
#################################################################################################


# Dependencia para observar si el usuario esta activo con cookie
#################################################################################################
def get_current_active_user_cookie(current_user: Usuario = Depends(get_current_user_cookie)) -> Usuario:
    
    if not current_user.is_active:
        raise HTTPException(status_code=400, detail="Usuario inactivo")
    return current_user
#################################################################################################

# Dependencia para observar si el usuario es root con cookie
#################################################################################################
def get_current_active_root_cookie(current_user: Usuario = Depends(get_current_active_user_cookie)) -> Usuario:
    
    if not current_user.is_root:
        raise HTTPException(status_code=400, detail="El usuario no tiene privilegios de administrador")
    return current_user
#################################################################################################

# Dependencia de token FastAPI para la seguridad
#################################################################################################
oauth2_schema = OAuth2PasswordBearer(tokenUrl = "/login/access-token") # Faltara aca completar la URL con el Host ¿?
#################################################################################################

# Dependencia para obtener usuario actual a partir del token
#################################################################################################
def get_current_user(
    session: Session = Depends(get_session)
    ,token: str = Depends(oauth2_schema)
    ) -> Usuario:

    try:
        payload  = jwt.decode(token, settings.SECRET_KEY, algorithms = [settings.ALGORITHM])
        token_data = TokenPayload(**payload)
    
    except (JWTError, ValidationError):
        raise HTTPException(
            status_code = status.HTTP_401_UNAUTHORIZED
            ,detail = "No se puede validar las credenciales"
            ,headers = {"WWW-Authenticate": "Bearer"}
            )
    
    usuario = UsuarioService(session).read_user_by_id(token_data.sub)
    
    if usuario is None:
        raise HTTPException(
            status_code = status.HTTP_404_NOT_FOUND
            ,detail = "Usuario no encontrado"
            )

    return handle_result(usuario)
#################################################################################################

# Dependencia para observar si el usuario esta activo 
#################################################################################################
def get_current_active_user(current_user: Usuario = Depends(get_current_user)) -> Usuario:
    
    if not current_user.is_active:
        raise HTTPException(status_code=400, detail="Usuario inactivo")
    return current_user
#################################################################################################

# Dependencia para observar si el usuario es root 
#################################################################################################
def get_current_active_root(current_user: Usuario = Depends(get_current_active_user)) -> Usuario:
    
    if not current_user.is_root:
        raise HTTPException(status_code=400, detail="El usuario no tiene privilegios de administrador")
    return current_user
#################################################################################################