# Importaciones relacionadas con los tipos de datos
from pydantic import EmailStr
# Importacion de framework fastapi
from fastapi import APIRouter, Depends, status, Query, Body
from fastapi.responses import HTMLResponse
from fastapi import Request, Response
# Importacion de servicios de logica y crud
from app.services.usuario import UsuarioService
# Importacion relacionada con dependencias
from app.dependencies import get_session, get_current_user, get_current_active_user, get_current_active_root, get_current_user_cookie, get_current_active_user_cookie, get_current_active_root_cookie
# Importaciones relacionados son orm sqlmodel y sqlalchemy
from sqlmodel import Session
# Importaciones relacionados con modelos y esquemas
from app.models.usuario_model import Usuario
from app.schemas.usuario import UsuarioCreate, UsuarioRead# esquemas
# Importamos controlador de resultados
from app.utils.service_result import handle_result
# Importacion para los templates
from app import main

router = APIRouter()

#Falta registro de usuarios con asignacion de rol por parte del administrador

#Falta template para registrar usuario con logica de seguridad para repetir contraseña y expresiones regulares
#Fata analizar las excepciones producidas por la dependencia para que lleguen hasta el controlador y que se retorne una redireccion utilizando el patron POST/REDIRECT/GET
#Vista para registrar usuarios
#NOTA: Analizar como unificar el get y post asociados a la funcion vista create_user
#################################################################################################
@router.get(
    "/usuario/crear"
    ,response_class=HTMLResponse
    ,tags=["Usuarios"]
    )
async def create_user(
    request: Request
    #,current_user: str = Depends(get_current_user_cookie)
    ):
    #generar token csrf e ingresar al contexto para almacenar como campo oculto en formulario
    return main.templates.TemplateResponse("views/usuario/create_user.html", {"request":request})
#################################################################################################

# Crear o Registrar un Usuario (Created) (Posee excepciones personalizadas, falta redirecciones con patron GET/POST/REDIRECT) (Falta dependencia de usuario root)
# Hacer pruebas
#################################################################################################
@router.post(
    "/usuario/crear"
    ,response_model = UsuarioRead
    ,status_code = status.HTTP_201_CREATED
    ,tags = ["Usuarios"]
    )
async def create_user(
    *
    ,session: Session = Depends(get_session)
    ,usuario: UsuarioCreate
    #Cremos que falata añadir token sl esquema de created para poder decodificar y confimar token
    #,current_user: Usuario = Depends(get_current_active_root)
    ):
    '''
    Crear un usuario
    '''
    result = UsuarioService(session).create_user(usuario)
    
    return handle_result(result)
    
#################################################################################################

# Confirmacion de usuario creado ¿? Analizar si el metodo es get o post (Posee excepciones personalizadas, falta redirecciones con patron GET/POST/REDIRECT)
#################################################################################################
@router.get(
    "/usuario/confirmar/{token}"
    ,response_model=dict
    ,status_code = status.HTTP_200_OK
    ,tags=["Usuarios"]
)
async def commit_user(
    *
    ,token: str     
    ,session : Session = Depends(get_session)
    ): 
    """
    Confirmar usuario creado
    """ 
    result=UsuarioService(session).commit_user(token=token)
    
    if result.success==False:
        return handle_result(result)
    else:
        return handle_result(result)
#################################################################################################

# Template cambiar email para usuarios registrados
#################################################################################################
@router.get(
    "/usuario/template-cambiar-email"
    ,response_class=HTMLResponse
    ,tags=["Usuarios"]
    )
async def cambiar_email_template(
    request: Request
    ):
    '''
    Template HTML para cambiar email
    '''
    
    return main.templates.TemplateResponse("views/login/cambiar_email.html", {"request":request})
#################################################################################################

# Cambiar email (Posee excepciones personalizadas, falta redirecciones con patron GET/POST/REDIRECT)
#################################################################################################
@router.post(
    "/usuario/cambiar-email"
    ,response_model=dict
    ,status_code = status.HTTP_200_OK
    ,tags=["Usuarios"] 
    )
async def cambiar_email(
    *
    ,email: EmailStr = Body(...,embed=True)
    ,session : Session = Depends(get_session)
    ,current_user: Usuario = Depends(get_current_active_user_cookie) 
    ):
    """
    Cambiar Email para usuarios registrados
    """
    result=UsuarioService(session).cambiar_email(email=email, usuario=current_user)
    
    if result.success==False:
        return handle_result(result)
    else:
        return handle_result(result)
#################################################################################################

# Confirmacion de cambio de email ¿? Analisar si es metodo get o post (Posee excepciones personalizadas, falta redirecciones con patron GET/POST/REDIRECT)
#################################################################################################
@router.get(
    "/usuario/confirmacion-email-nuevo/{token}"
    ,response_model=dict
    ,status_code = status.HTTP_200_OK
    ,tags=["Usuarios"]
)
async def commit_email_new(
    *
    ,token: str     
    ,session : Session = Depends(get_session)
    ): 
    """
    Confirmar cambio de email
    """ 
    result=UsuarioService(session).commit_email_new(token=token)
    
    if result.success==False:
        return handle_result(result)
    else:
        return handle_result(result)
#################################################################################################

# Template para cambiar contraseña de usuario conectado
#################################################################################################
@router.get(
    "/usuario/template-cambiar-contraseña"
    ,response_class=HTMLResponse
    ,tags=["Usuarios"]
    )
async def cambiar_contraseña_template(
    request: Request
    ):
    '''
    Template HTML para cambiar contraseña de usuarios conectados
    '''
    
    return main.templates.TemplateResponse("views/login/cambiar_contraseña.html", {"request":request})
#################################################################################################

# Actualizar contraseña (Posee excepciones personalizadas, falta redirecciones con patron GET/POST/REDIRECT)
#################################################################################################
@router.post(
    "/usuario/cambiar-contraseña"
    ,response_model=dict
    ,status_code = status.HTTP_200_OK
    ,tags=["Usuarios"]
)
async def cambiar_contraseña(
    contraseña: str = Body(...,embed=True)
    ,nueva_contraseña: str = Body(...,embed=True)
    ,session: Session = Depends(get_session)
    ,current_user: Usuario = Depends(get_current_active_user_cookie)
    ):
    """
    Cambiar contraseña para usuarios conectados
    """ 
    result=UsuarioService(session).cambiar_contraseña(contraseña=contraseña,nueva_contraseña=nueva_contraseña, usuario=current_user)
    
    if result.success==False:
        return handle_result(result)
    else:
        return handle_result(result)
#################################################################################################

#Vamos aca ......

# Mostrar todos los usuarios con todas las columnas (Read all)
#################################################################################################
@router.get(
    "/usuario/todos"
    ,response_model = list[UsuarioRead]
    ,status_code = status.HTTP_200_OK
    ,tags = ["Usuarios"]
    )
async def read_users(
    *
    ,session: Session = Depends(get_session)
    #,current_user: Usuario = Depends(get_current_user_cookie)
    ,current_user: Usuario = Depends(get_current_user)
    #,current_user: Usuario = Depends(get_current_active_root)
    ):
    '''
    Mostrar todos los usuarios
    '''
    result = UsuarioService(session).read_users()
    
    return handle_result(result)
#################################################################################################

# Template mostrar todos los usuarios con todas las columnas sin paginacion (Read all)
#################################################################################################
@router.get(
    "/usuario/all"
    ,response_class=HTMLResponse
    ,tags=["Usuarios"]
    )
async def read_users(
    *
    ,session: Session = Depends(get_session)
    ,request: Request
    #,current_user: Usuario = Depends(get_current_user_cookie)
    #,current_user: Usuario = Depends(get_current_active_root)
    ):
    '''
    Mostrar todos los usuarios
    '''
    result = UsuarioService(session).read_users()

    return main.templates.TemplateResponse("views/usuario/read_users.html", {"request":request,"usuarios":handle_result(result)})
#################################################################################################

#Template para crear curso a partir de usuario
#################################################################################################
@router.get(
    "/curso/crear/{plan_estudio_id}"
    ,response_class=HTMLResponse
    ,status_code=status.HTTP_200_OK
    ,tags=["Usuarios"]
    )
async def crear_curso_usuario(
    *
    ,plan_estudio_id: int
    ,session: Session = Depends(get_session)
    ,request: Request
    ):
    result = UsuarioService(session).read_users()
     
    return main.templates.TemplateResponse("views/usuario/crear_curso_usuario.html", {"request": request, "usuarios":handle_result(result),"plan_estudio_id":plan_estudio_id})
#################################################################################################

# Mostrar todos los usuarios, pero teniendo en cuenta el osset y limit como parametros de query
#################################################################################################
@router.get(
    "/usuario/todos/o-l"
    ,response_model=list[UsuarioRead]
    ,status_code=status.HTTP_200_OK
    ,tags=["Usuarios"]
    )
async def read_usuarios_o_l(
    *
    ,offset: int = Query(default=0)
    ,limit: int = Query(default=100, lte=100)
    ,session: Session = Depends(get_session)
    #,current_user: Usuario = Depends(get_current_active_root)
    ):
    '''
    Mostrar numero determinado de usuarios
    '''
    result = UsuarioService(session).read_usuarios_o_l(offset,limit)

    return handle_result(result)
#################################################################################################

# Mostrar solo un usuario de acuerdo a su id (Read by id)
#################################################################################################
@router.get(
    "/usuario/{user_id}"
    ,response_model=UsuarioRead
    ,status_code=status.HTTP_200_OK
    ,tags=["Usuarios"]
    )
async def read_user_by_id(
    *
    ,user_id: int
    ,session: Session = Depends(get_session)
    #,current_user: Usuario = Depends(get_current_active_root)
    ):
    '''
    Mostrar usuario por su id
    '''
    result = UsuarioService(session).read_user_by_id(user_id)

    return handle_result(result)
#################################################################################################

# Template mostrar solo un usuario de acuerdo a su id (Read by id)
#################################################################################################
@router.get(
    "/usuario/ver/{user_id}"
    ,response_class=HTMLResponse
    ,tags=["Usuarios"]
    )
async def read_user_by_id(
    *
    ,user_id: int
    ,session: Session = Depends(get_session)
    ,request: Request
    #,current_user: Usuario = Depends(get_current_active_root)
    ):
    '''
    Mostrar usuario por su id
    '''
    result = UsuarioService(session).read_user_by_id(user_id)

    return main.templates.TemplateResponse("views/usuario/read_user_by_id.html", {"request":request,"usuario":handle_result(result)})
#################################################################################################

# Eliminar un usuario (Delete)
#################################################################################################
@router.delete(
    "/usuario/{user_id}"
    ,status_code=status.HTTP_202_ACCEPTED
    ,tags=["Usuarios"]
    )
async def delete_user(
    *
    ,user_id: int
    ,session: Session = Depends(get_session)
    #,current_user: Usuario = Depends(get_current_active_root)
    ):
    '''
    Eliminar un usuario por su id
    '''
    result = UsuarioService(session).delete_user(user_id)

    return handle_result(result)
#################################################################################################