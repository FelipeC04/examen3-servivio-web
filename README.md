# Examen 3 — Servicio Web con Docker

Este es mi proyecto del examen 3 de Servicios Telemáticos. 
La idea es desplegar una página web usando contenedores Docker en AWS.

## ¿Qué tiene el proyecto?

Una página web hecha con Python y Flask que muestra información 
del servidor donde está corriendo, y también tiene un juego de Pac-Man.

## Archivos

- `app.py` — el código de la página web y el juego
- `Dockerfile` — para construir el contenedor
- `requirements.txt` — las librerías que necesita Python
- `deploy.sh` — script para desplegar todo de una

## Cómo desplegarlo

Primero necesitas tener Docker instalado. Si estás en Ubuntu:

```bash
sudo apt update
sudo apt install -y docker.io
sudo systemctl start docker
sudo systemctl enable docker
```

Luego clonas el repo y lo corres:

```bash
git clone https://github.com/Felipec04/examen3-servivio-web.git
cd examen3-servicio-web
bash deploy.sh
```

Con eso solo ya debería estar corriendo en el puerto 80.

Si quieres hacerlo manual sin el script:

```bash
docker build -t servicio-web .
docker run -d -p 80:80 --name mi-servicio --restart always servicio-web
```

## Verificar que funciona

```bash
docker ps
```




Si aparece el contenedor corriendo, abres el navegador y vas a:
