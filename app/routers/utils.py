from fastapi import APIRouter, Depends
from fastapi.responses import HTMLResponse, Response
from pydantic import EmailStr
from typing import Any
from app.utils.email import send_test_email
from app.models.usuario_model import Usuario
from app.dependencies import get_current_active_root
from app.utils.pdfs import generar_html, generar_pdf

router = APIRouter()

#Probando envio de correos
#################################################################################################
@router.post(
    "/test_email/"
    ,response_model = dict
    ,status_code = 201
    ,tags = ["Utils"]
    )
async def test_email(
    email_para: EmailStr
    #,current_user: Usuario = Depends(get_current_active_root)
    ) -> Any:
    """
    Email test
    """
    send_test_email(email_para = email_para)

    return {"msg": f"Test de email enviado a {email_para}"}
#################################################################################################

#Probando generacion de html con jinja2
#################################################################################################
@router.get(
    "/test-template"
    ,response_class=HTMLResponse
    ,tags=["Utils"]
    )
async def test_template():
    html=generar_html(context={"name":"Juli"},name_template="prueba2.html")
    return html
#################################################################################################

#Probando generacion de pdf
#################################################################################################
@router.get(
    "/test-pdf"
    ,tags=["Utils"]
    )
async def test_pdf():
    html=generar_html(context={"name":"Juli"},name_template="prueba2.html")
    pdf=generar_pdf(html)
    headers = {'Content-Disposition': f'attachment; filename="test_pdf.pdf"'}
    
    return Response(bytes(pdf), headers=headers, media_type='application/pdf')
#################################################################################################