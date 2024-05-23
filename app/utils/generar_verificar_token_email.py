# Importaciones relacionadas con los tipos de datos
from typing import Any, Optional
from datetime import datetime, timedelta
from pydantic import ValidationError
# Importamos JWT
from jose import jwt, JWTError
# Importacion de framework fastapi
from fastapi import HTTPException, status
# Importamos VARIABLES DE ENTORNO
from app.config.config import settings #VARIABLES DE ENTORNO
# Importaciones relacionados con modelos y esquemas
from app.schemas.token import TokenPayload

# Generar token para cambiar contraseña para usuarios no conectados
#################################################################################################
def generate_password_reset_token(subject: str|Any) -> str:
    
    delta = timedelta(hours=settings.EMAIL_RESET_TOKEN_EXPIRE_HOURS) #VARIABLES DE ENTORNO
    now = datetime.utcnow()
    expires = now + delta
    exp = expires.timestamp()
    to_encode = {"exp": exp, "nbf": now, "sub": str(subject)}
    encoded_jwt = jwt.encode(
        to_encode
        ,settings.SECRET_KEY
        ,algorithm=settings.ALGORITHM
        )
    return encoded_jwt
#################################################################################################

# Generar token para confirmar usuario creado
#################################################################################################
def generate_token_commit_user(subject: str|Any) -> str:
    
    delta = timedelta(hours=settings.EMAIL_CONFIRM_TOKEN_EXPIRE_HOURS) #VARIABLES DE ENTORNO
    now = datetime.utcnow()
    expires = now + delta
    exp = expires.timestamp()
    to_encode = {"exp": exp, "nbf": now, "sub": str(subject)}
    encoded_jwt = jwt.encode(
        to_encode
        ,settings.SECRET_KEY
        ,algorithm=settings.ALGORITHM
        )
    return encoded_jwt
#################################################################################################

# Verificar token para cambio de contraseña de usuario no conectado y para confirmar usuario creado
#################################################################################################
def verify_token_passwordrecovery_and_commit_user(token:str) -> Optional[str]:
    
    try:
        payload  = jwt.decode(token, settings.SECRET_KEY, algorithms = [settings.ALGORITHM])
        token_data = TokenPayload(**payload)
        id = token_data.sub
        return id
    except (JWTError, ValidationError):
        return None
#################################################################################################

# Generar token para cambiar email para usuarios conectados
#################################################################################################
def generate_token_cambiar_email(email: str|Any, id: int) -> str:
    
    subject = str({"id":id,"email":email})
    delta = timedelta(hours=settings.EMAIL_CONFIRM_EMAIL_NEW_TOKEN_EXPIRE_HOURS) #VARIABLES DE ENTORNO
    now = datetime.utcnow()
    expires = now + delta
    exp = expires.timestamp()
    to_encode = {"exp": exp, "nbf": now, "sub": subject}
    encoded_jwt = jwt.encode(
        to_encode
        ,settings.SECRET_KEY
        ,algorithm=settings.ALGORITHM
        )
    return encoded_jwt
#################################################################################################

# Verificar token para cambio de email de usuarios conectados
#################################################################################################
def verify_token_cambiar_email(token:str) -> Optional[str]:
    
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms = [settings.ALGORITHM])
        diciconario= eval(payload["sub"])
        id=diciconario["id"]
        email=diciconario["email"]
        return id,email
    except (JWTError, ValidationError):
        return None
#################################################################################################




