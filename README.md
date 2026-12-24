# CRUD RestFUL con FastAPI
Este proyecto es el desarrollo de una API RestFUL utilizando FastAPI que permite realizar operacions CRUD sobre productos que se encuentran en una base de datos.

## Instalación y Configuración
1. Clonar el repositorio

'git clone https://github.com/jordoneze/FastAPI_CRUD'

2. Entrar a la carpeta

'cd nombre_del_proyecto'

3. Instalar las dependencias

'pip install fastapi uvicorn sqlalchemy pymysql'

4. Crear la base de datos, ejecutando en MySQL:

'CREATE DATABASE nombre_de_la_base;'

5. Crear un archivo .env a partir de env.example y remplazar usuario y contraseña adecuadamente.

6. Ejecutar el proyecto con:

'python3 -m uvicorn app.main:app --reload'

La API estara disponible en: http://127.0.0.1:8000