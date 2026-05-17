# Imagen base oficial de Python
FROM python:3.11-slim

# Metadatos del contenedor
LABEL maintainer="TuNombre"
LABEL description="Servicio web telemático - Examen 3"

# Directorio de trabajo dentro del contenedor
WORKDIR /app

# Copiar e instalar dependencias primero (mejor uso de caché)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el resto del código
COPY . .

# Puerto que expone el contenedor
EXPOSE 80

# Comando que arranca la aplicación
CMD ["python", "app.py"]
