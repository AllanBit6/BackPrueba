# BackPrueba

API backend básica creada con Python y Flask.

## Requisitos

- Python 3
- pip

## Levantar el proyecto

```bash
pip install -r requirements.txt
python server.py
```

En Windows, si `python` no está disponible, usa `py`:

```bash
py server.py
```

Flask deja la API disponible por defecto en `http://localhost:5000`.

## Endpoints

Los endpoints se encuentran en las rutas de la aplicación. Para probarlos, usa una herramienta como Postman, Insomnia o `curl`.

Ejemplo:

```bash
curl http://localhost:5000/productos
```

Cada endpoint puede recibir parámetros por URL, query string o body. Las respuestas se devuelven normalmente en formato JSON.

## Despliegue en Render

Render no usa el servidor de desarrollo de Flask (`python server.py`), sino un servidor de producción: **gunicorn**.

### 1. Agregar gunicorn a `requirements.txt`

```txt
Flask
gunicorn
```

Sube ese cambio a GitHub antes de crear el servicio.

### 2. Crear el servicio

1. Entra a [render.com](https://render.com) e inicia sesión con tu cuenta de GitHub.
2. Haz clic en **New** → **Web Service**.
3. Selecciona el repositorio del proyecto.
4. Llena la configuración así:

| Campo | Valor |
|-------|-------|
| Name | `backend-flask` (o el nombre que quieras) |
| Language | `Python 3` |
| Branch | `main` |
| Root Directory | Dejar vacío |
| Build Command | `pip install -r requirements.txt` |
| Start Command | `gunicorn --workers 1 server:app` |
| Instance Type | `Free` |

5. Haz clic en **Deploy Web Service** y espera a que termine el despliegue.
6. Render te dará una URL como `https://backend-flask.onrender.com`. Pruébala con:

```bash
curl https://backend-flask.onrender.com/productos
```

### Notas sobre el despliegue

- En `server:app`, `server` es el nombre del archivo (`server.py`) y `app` es la variable de Flask. Si renombras el archivo, cambia también el Start Command.
- Se usa `--workers 1` porque los productos se guardan en memoria. Con más workers, cada uno tendría su propia lista y los datos no coincidirían entre peticiones.
- En el plan Free los datos en memoria se pierden cada vez que el servicio se reinicia o se "duerme" por inactividad. La primera petición después de eso puede tardar unos segundos.
- Con **Auto-Deploy** activado, cada `git push` a `main` vuelve a desplegar la app.

## Notas

- Revisa el archivo de configuración para conocer el puerto y las variables de entorno.
- Si la aplicación usa una base de datos, asegúrate de configurar su conexión antes de iniciar el servidor.
