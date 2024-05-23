#! /usr/bin/env bash

# Deja que la DB comience

echo "##### Hola, este es un mensaje desde el script bash para ver que esta corriendo.####"
echo "##### A continuacion vamos a ejecutar el script de python.####"

python /app/app/database/session.py

echo "##### El script python se ejecuto correctamente ####"

#Luego podemos ejecutar migraciones en caso de que las haya, entonces el script sesion ya solo serviria para verificar la conexion con la base de datos

#Luego podemos crear data inicial en caso de ser necesario