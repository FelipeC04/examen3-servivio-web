#!/bin/bash

# Script de despliegue automático — Examen 3

echo "================================="
echo "  Desplegando Servicio Web..."
echo "================================="

# Detener y eliminar contenedor anterior si existe
docker stop mi-servicio 2>/dev/null
docker rm mi-servicio 2>/dev/null

# Construir la imagen
echo "Construyendo imagen Docker..."
docker build -t servicio-web .

# Correr el contenedor
echo "Iniciando contenedor..."
docker run -d \
  -p 80:80 \
  --name mi-servicio \
  --restart always \
  servicio-web

echo "================================="
echo "Servicio corriendo en:"
echo "http://$(curl -s ifconfig.me)"
echo "================================="
