## Iniciar proyecto de desarrollo local desde cero

1) 

a) Instalar Ubuntu (particionando el disco):

    Preferiblemente tener instalado Ubuntu 22.04.3 LTS (Jammy) 
    (Falta documentación)

b) Instalar ubuntu en windows con wsl:
    
    (Falta documentación)

2) Instalar python (Superior a 3.10):

Preferiblemente tener instalado Python version 3.10.12
(Falta documentación)

3) Instalar pip (administrador de paquetes):

(Falta documentación)

4) Establecer entorno virtual:

(Falta documentación)

```bash
virtualenv env --python=python3
```

5) Activa el entorno virtual en linux:

```bash
source env/bin/activate
```

6) Instalar dependencias y asignarlas en requirements.txt

```bash
pip install fastapi
pip install sqlmodel
```

```bash
python -m pip freeze > requirements.txt 
```

7) Crea archivo `.env` con variables de entorno necesarias

```bash
touch .env
```

8) Establecemos la estructura de carpetas del proyecto y el codigo

```bash
prueba
├── app
│   ├── config
│   │   └── config.py
│   ├── main.py
├── data_fake_desarrollo.sql
├── docker-compose.override.yml
├── docker-compose.traefik.yml
├── docker-compose.yml
├── Dockerfile
├── .dockerignore
├── env
│   ├── bin
│   │   ├── ...
│   ├── ...   
├── .env_example
├── .gitignore
├── LICENSE
└── README.md
└── requirements.txt
```

## Ejecutar la aplicacion localmente

Para ejecutar tu aplicacion ingresa los siguientes comandos para ejecutar el servidor de aplicaciones uvicorn

```bash
uvicorn app.main:app --reload 
```

* Visita `http://localhost:8000/` en tu navegador para acceder a la aplicacion

* Visita `http://localhost:8000/docs` en tu navegador para acceder a la documentación interactiva de la API generada automáticamente por FastAPI

## Subir a github.

Deseamos subir nuestro proyecto a github para ello vamos a ejecutar los siguientes pasos

1) Creamos repositorio en github sin archivo readme.md ya que se encuentra en local.

2) Configuramos proyecto localmente

git init
git add *
git commit -m "mi primer commit"

Conectar repositorio local con repositorio remoto 

git remote add origin https://github.com/apoyoticsmedicina/prueba.git
git branch -M main
git push -u origin main

## Iniciar proyecto de desarrollo desde repositorio

1) 

a) Instalar Ubuntu (particionando el disco):

    Preferiblemente tener instalado Ubuntu 22.04.3 LTS (Jammy) 
    (Falta documentación)

b) Instalar ubuntu en windows con wsl:
    
    (Falta documentación)

2) Instalar python (Superior a 3.10):

Preferiblemente tener instalado Python version 3.10.12
(Falta documentación)

3) Instalar pip (administrador de paquetes):

(Falta documentación)

4) Clonar el repositorio (debe contar con git):

```bash
git clone https://github.com/apoyoticsmedicina/Programacion-Academica-2023.git
```

```bash
cd codigo_prueba
```

5) Establecer entorno virtual:

(Falta documentación)

```bash
virtualenv env --python=python3
```

6) Activa el entorno virtual en linux:

```bash
source env/bin/activate
```

7) Instalar dependendencias:

```bash
pip install -r requirements.txt
```

8) Crea archivo `.env` con variables de entorno necesarias

```bash
touch .env
```

## Licencia

Este proyecto está licenciado bajo la Licencia MIT.




