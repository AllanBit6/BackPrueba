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

## Notas

- Revisa el archivo de configuración para conocer el puerto y las variables de entorno.
- Si la aplicación usa una base de datos, asegúrate de configurar su conexión antes de iniciar el servidor.
