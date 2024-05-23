from jinja2 import Environment, FileSystemLoader
from weasyprint import HTML, CSS

def generar_html(context:dict, name_template:str):
    enviroment = Environment(loader=FileSystemLoader("app/templates/pdf")) # Entorno jinja
    template_programacion_academica = enviroment.get_template(name_template)
    html=template_programacion_academica.render(context)
    return html

def generar_pdf(html):
    pdf=HTML(string=html, base_url='/app/app/static/images').write_pdf(stylesheets=[CSS(string='@page {size: landscape}')]) #Analisar esta base url 
    return pdf