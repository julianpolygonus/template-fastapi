#! /usr/bin/env bash

# Deja que la DB comience

echo "##### Verificando entorno #####"
which python
python --version
env | grep VIRTUAL_ENV
env | grep SQLITE_URL

echo "##### Hola, este es un mensaje desde el script bash para ver que esta corriendo.####"
echo "##### A continuacion vamos a ejecutar el script de python para verificar conexion a base de datos.####"

python -m app.database.session

# Verificar si el comando anterior tuvo éxito
if [ $? -ne 0 ]; then
    echo "Error: Falló la verificación de la base de datos."
    exit 1
fi

echo "##### El script python se ejecuto correctamente ####"

echo "##### Vamos a ejecutar las migraciones con alembic para generar las tablas ####"

# Run migrations
export PYTHONDONTWRITEBYTECODE=1 && python -m alembic upgrade head

# Verificar si el comando anterior tuvo éxito
if [ $? -ne 0 ]; then
    echo "Error: Falló la ejecución de las migraciones."
    exit 1
fi

echo "##### Migraciones ejecutadas con exito ####"

#Estamos ejecutando migraciones, entonces el script sesion ya solo serviria para verificar la conexion con la base de datos

#Luego podemos crear data inicial en caso de ser necesario