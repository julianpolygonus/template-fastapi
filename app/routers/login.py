# Importaciones relacionadas con los tipos de datos
from pydantic import EmailStr
# Importamos dependencia de FastAPI para la seguridad
from fastapi.security import OAuth2PasswordRequestForm
# Importacion de framework fastapi
from fastapi import APIRouter, Depends, status, Body
from fastapi.responses import HTMLResponse
from fastapi import Request, Response
# Importacion de servicios de logica y crud
from app.services.usuario import UsuarioService
# Importacion relacionada con dependencias
from app.dependencies import get_session, get_current_user, get_current_user_cookie
# Importaciones relacionados son orm sqlmodel y sqlalchemy
from sqlmodel import Session
# Importaciones relacionados con modelos y esquemas
from app.schemas.token import Token
# Importamos modelo para las dependencias del usuario
from app.models.usuario_model import Usuario
# Importamos controlador de resultados
from app.utils.service_result import handle_result
# Importacion para los templates
from app import main

router = APIRouter()

#Vista para autenticarse
#NOTA: Analizar como unificar el get y post asociados a la funcion vista authenticate
#################################################################################################
@router.get(
    "/login/authenticate"
    ,response_class=HTMLResponse
    ,tags=["Login"]
    )
async def authenticate(
    request: Request
    ):
    
    return main.templates.TemplateResponse("views/login/authenticate.html", {"request":request})
#################################################################################################
  
#Login autenticacion con cookie (Posee excepciones personalizadas)
#(Falta redireccion utilizando el patron POST/REDIRECT/GET)
#Analizar si es mejor que el patron POST/REDIRECT/GET se presente en la capa de presentacion utilizando javascript (Actualmente esta con js)
#Analizar si es mejor que la cookie se cree en el modulo de servicios y solo tener un return aca
#################################################################################################
@router.post(
    "/login/authenticate"
    ,response_model = Token
    ,status_code = status.HTTP_200_OK
    ,tags=["Login"]
    )
async def authenticate(
    *
    ,response: Response
    ,session: Session = Depends(get_session)
    ,form_data: OAuth2PasswordRequestForm = Depends()
    ):
    
    result = UsuarioService(session).authenticate(email= form_data.username, password= form_data.password)
    if result.success==False:
        return handle_result(result) 
    else:
        token_resul= handle_result(result)['access_token']
        response.set_cookie("session", token_resul,secure=True,httponly=True,samesite="lax")
        return handle_result(result)
#################################################################################################

#Test de login autenticacion con cookie, solo los usuarios autenticados pueden ingresar
#################################################################################################
@router.post(
    "/login/test-autenticarse"
    ,response_model=Usuario
    ,tags=["Login"]
    )
async def tex_token(
    current_user: Usuario = Depends(get_current_user_cookie)
    ):
    """
    Test token de acceso
    """
    
    return current_user 
#################################################################################################

#Logout o salirse de la aplicacion (Falta redireccion utilizando el patron POST/REDIRECT/GET)
#Analizar si es mejor que el patron POST/REDIRECT/GET se presente en la capa de presentacion utilizando javascript (Actualmente esta con js)
#Fata analizar las excepciones producidas por la dependencia para que lleguen hasta el controlador y que se retorne una redireccion utilizando el patron POST/REDIRECT/GET
#################################################################################################
@router.post(
    "/login/logout"
    ,tags=["Login"]
    )
async def logout(
    response: Response
    #,current_user: str = Depends(get_current_user_cookie)
    ):

    response.delete_cookie("session")
    return {"ok": True}
#################################################################################################

#Vista para enviar email de restablecer contraseña
#NOTA: Analizar como unificar el get y post asociados a la funcion vista email_restablecer_contraseña (Usuario no esta logueado)
#################################################################################################
@router.get(
    "/login/email-restablecer-contraseña"
    ,response_class=HTMLResponse
    ,tags=["Login"]
    )
async def email_restablecer_contraseña(
    request: Request
    ):
    
    return main.templates.TemplateResponse("views/login/email_restablecer_contraseña.html", {"request":request})
#################################################################################################

#Envia Email para restablecer contraseña (Usuario no esta logueado) (Posee excepciones personalizadas, falta redirecciones con patron POST/REDIRECT/GET)
#Analizar si es mejor que el patron POST/REDIRECT/GET se presente en la capa de presentacion utilizando javascript (Actualmente esta con js)
#################################################################################################
@router.post(
    "/login/email-restablecer-contraseña"
    ,response_model=dict
    ,status_code = status.HTTP_200_OK
    ,tags=["Login"]
    )
async def email_restablecer_contraseña(
    *
    ,by_email: EmailStr = Body(...,embed=True)
    ,session : Session = Depends(get_session)
    ):  
    """
    Enviar correo para restablecer contraseña
    """ 
    result=UsuarioService(session).email_restablecer_contraseña(by_email=by_email)
    
    return handle_result(result)
#################################################################################################

#Vista para restablecer contraseña
#NOTA: Analizar como unificar el get y post asociados a la funcion vista restablecer_contraseña (Usuario no esta logueado)
#################################################################################################
@router.get(
    "/login/restablecer-contraseña"
    ,response_class=HTMLResponse
    ,tags=["Login"]
    )
async def restablecer_contraseña(
    request: Request
    ,token: str 
    ):
    
    return main.templates.TemplateResponse("views/login/restablecer_contraseña.html", {"request":request,"token":token})
#################################################################################################

#Cambiar contraseña (Usuario no esta logueado) (Posee excepciones personalizadas, falta redirecciones con patron POST/REDIRECT/GET)
#Analizar si es mejor que el patron POST/REDIRECT/GET se presente en la capa de presentacion utilizando javascript (Actualmente esta con js)
#################################################################################################
@router.post(
    "/login/restablecer-contraseña"
    ,response_model=dict
    ,status_code = status.HTTP_200_OK
    ,tags=["Login"]
    )
async def restablecer_contraseña(
    *
    ,token: str = Body(...)
    ,new_password: str = Body(...)
    ,session : Session = Depends(get_session)
    ):
    """
    Restablecer contraseña
    """
    result=UsuarioService(session).restablecer_contraseña(token=token,new_password=new_password)
    
    return handle_result(result) 
#################################################################################################

#Login FastAPI para APIS (analizar mas adelante)
#################################################################################################
@router.post(
    "/login/access-token"
    ,response_model = Token
    ,status_code = status.HTTP_200_OK
    ,tags=["Login"]
    )
async def login_access_token(
    *
    ,session: Session = Depends(get_session)
    ,form_data: OAuth2PasswordRequestForm = Depends()
    ):
    """
    OAuth2 compatible token login, get an access token for future requests
    """
    token = UsuarioService(session).authenticate(username= form_data.username, password= form_data.password)

    return handle_result(token)
#################################################################################################

#Test Login FastAPI
#################################################################################################
@router.post(
    "/login/test-token"
    ,response_model=Usuario
    ,tags=["Login"]
    )
async def tex_token_fastapi(
    current_user: Usuario = Depends(get_current_user)
    ):
    """
    Test token de acceso
    """
    
    return current_user 
#################################################################################################