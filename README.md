# CRUD RestFUL con FastAPI
Este proyecto es el desarrollo de una API RestFUL utilizando FastAPI que permite realizar operacions CRUD sobre productos que se encuentran en una base de datos.

## Instalación y Configuración
### Clonar el repositorio

`git clone https://github.com/jordoneze/FastAPI_CRUD`

### Entrar a la carpeta

`cd nombre_del_proyecto`

### Instalar las dependencias

`pip install fastapi uvicorn sqlalchemy pymysql`

### Crear la base de datos, ejecutando en MySQL:

`CREATE DATABASE nombre_de_la_base;`

### Crear un archivo .env a partir de env.example y remplazar usuario y contraseña adecuadamente.

### Ejecutar el proyecto con:

`python3 -m uvicorn app.main:app --reload`

La API estara disponible en: http://127.0.0.1:8000

## Documentación automática en /docs

## Pruebas con Postman
Se recomienda realizar las pruebas en el siguiente orden:

1. Crear producto
2. Listar productos
3. Actualizar producto
4. Obtener producto por ID
5. Eliminar producto

Y si se han agregado productos previamente verificar que la id en la direccion es correcta respecto a las acciones de actualizar, obtener y eliminar.
