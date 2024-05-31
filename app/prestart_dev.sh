#! /usr/bin/env bash

# Deja que la DB comience

echo "##### Hola, este es un mensaje desde el script bash para ver que esta corriendo.####"
echo "##### A continuacion vamos a ejecutar el script de python para verificar conexion a base de datos.####"

python -m app.database.session

echo "##### El script python se ejecuto correctamente ####"

echo "##### El script python se ejecuto correctamente ####"

echo "##### Vamos a ejecutar las migraciones con alembic para generar las tablas ####"

# Run migrations
alembic upgrade head

echo "##### Migraciones ejecutadas con exito ####"

#Luego podemos ejecutar migraciones en caso de que las haya, entonces el script sesion ya solo serviria para verificar la conexion con la base de datos

#Luego podemos crear data inicial en caso de ser necesario