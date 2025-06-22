# Importaciones relacionadas con los tipos de datos
from typing import Any, Optional
from pydantic import EmailStr
from pathlib import Path
# Importaciones relacionadas con envio de emails
import emails
from emails.template import JinjaTemplate
import logging
# Importamos VARIABLES DE ENTORNO
from app.config.config import settings #VARIABLES DE ENTORNO

# Nota: !IMPORTANTE¡ Para enviar Emails recuerde revisar primero la configuracion de seguridad de aplicacion de terceros en gmail, esta opcion debe estar permitida y segundo estar conectado a red wifi o internet que no tenga restriccion de envio de correos como el caso de la udea
# Ademas recuerde tener la VPN desactivada

#Enviar correos electronicos para un correo determinado, con un asunto y un template html
#################################################################################################
def send_email(
    email_para: EmailStr
    ,asunto_template: str = ""
    ,html_template: str = ""
    ,environment: dict[str, Any] = {}
    ) -> None:
    
    mensaje = emails.Message(
        subject=JinjaTemplate(asunto_template)
        ,html=JinjaTemplate(html_template)
        ,mail_from=(settings.EMAILS_FROM_NAME, settings.EMAILS_FROM_EMAIL)
    )
    
    smtp_options = {
        "host": settings.SMTP_HOST
        ,"port": settings.SMTP_PORT
        ,"tls": settings.SMTP_TLS
        ,"user": settings.SMTP_USER
        ,"password": settings.SMTP_PASSWORD
    }
    
    response = mensaje.send(to = email_para, render = environment, smtp = smtp_options)
    logging.info(f"resultado de email enviado {response}")
#################################################################################################

#Envio de test de correo electronico
#################################################################################################
def send_test_email(email_para: EmailStr) -> None:
    project_name = settings.PROJECT_NAME
    asunto = f"{project_name} - Test email"
    with open(Path(settings.EMAIL_TEMPLATES_DIR)/"test_email.html") as f:
        template_test = f.read()
    send_email(
        email_para=email_para
        ,asunto_template=asunto
        ,html_template=template_test
        ,environment={"project_name": project_name, "email": email_para},
    )
#################################################################################################

#Enviar email para confirmar cuenta de usuario registrada
#################################################################################################
def enviar_email_nueva_cuenta(
    email_para: EmailStr
    ,username: str
    ,password: str
    ,token: str
    ) -> None:
    
    project_name = settings.PROJECT_NAME
    subject = f"{project_name} - Nueva cuenta para usuario {username}"
    
    with open(Path(settings.EMAIL_TEMPLATES_DIR)/"nueva_cuenta.html") as f:
        template_nueva_cuenta = f.read() #Template para confirmar registro de cuenta
    
    server_host = settings.DOMAIN
    link = f"{server_host}/usuario/confirmar/{token}" #URL donde se confirma cuenta creada
    
    send_email(
        email_para=email_para
        ,asunto_template=subject
        ,html_template=template_nueva_cuenta
        ,environment={
            "project_name": settings.PROJECT_NAME
            ,"username": username
            ,"password": password
            ,"email": email_para
            ,"valid_hours": settings.EMAIL_CONFIRM_TOKEN_EXPIRE_HOURS #VARIABLE DE ENTORNO
            ,"link": link
        }
    )
#################################################################################################

#Enviar email para cambiar contraseña para usuarios no conectados
#################################################################################################  
def enviar_email_restablecer_contraseña(
    email_para: EmailStr
    ,username: str
    ,token: str
    ) -> None:
    
    project_name = settings.PROJECT_NAME
    subject = f"{project_name} - Restablecer contraseña para usuario {username}"
    
    with open(Path(settings.EMAIL_TEMPLATES_DIR)/"restablecer_contraseña.html") as f:
        template_restablecer_contraseña = f.read() #Template para restablecer contraseña
    
    server_host = settings.DOMAIN
    link = f"{server_host}/login/restablecer-contraseña/?token={token}" # Deben ser links de formularios #URL donde se ingresan datos para nueva contraseña
    
    send_email(
        email_para=email_para
        ,asunto_template=subject
        ,html_template=template_restablecer_contraseña
        ,environment={
            "project_name": settings.PROJECT_NAME
            ,"username": username
            ,"email": email_para
            ,"valid_hours": settings.EMAIL_RESET_TOKEN_EXPIRE_HOURS #VARIABLE DE ENTORNO
            ,"link": link
        }
    )
#################################################################################################

#Enviar email para cambiar email para usuarios conectados
#################################################################################################
def enviar_email_cambiar_email(
    email_para: EmailStr
    ,username: str
    ,token: str
    ) -> None:
    
    project_name = settings.PROJECT_NAME
    subject = f"{project_name} - Cambiar correo electrónico para usuario {username}"
    
    with open(Path(settings.EMAIL_TEMPLATES_DIR)/"cambiar_email.html") as f:
        template_cambiar_email = f.read() #Template para cambiar email
    
    server_host = settings.DOMAIN
    link = f"{server_host}/usuario/confirmacion-email-nuevo/{token}" #URL donde se confirma cambio de email
    
    send_email(
        email_para=email_para
        ,asunto_template=subject
        ,html_template=template_cambiar_email
        ,environment={
            "project_name": settings.PROJECT_NAME
            ,"username": username
            ,"email": email_para
            ,"valid_hours": settings.EMAIL_CONFIRM_EMAIL_NEW_TOKEN_EXPIRE_HOURS #VARIABLE DE ENTORNO
            ,"link": link
        }
    )
#################################################################################################