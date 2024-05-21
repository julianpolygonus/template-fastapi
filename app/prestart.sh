#! /usr/bin/env bash

# Let the DB start
sleep 20;

echo "##### Hola, este es un mensaje desde el script bash para ver que esta corriendo.####"

echo "##### A continuacion vamos a ejecutar el script de python.####"

python /app/app/database/session.py

echo "##### El script python se ejecuto correctamente ####"

#Luego podemos ejecutar migraciones

#Luego podemos crear data inicial