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

Como seccion principal se tiene:

<img width="1831" height="621" alt="image" src="https://github.com/user-attachments/assets/c7db9f93-b02f-42d4-9a6e-41fe2333310c" />

Al dar clic en POST - Add Product y dar la informacion necesaria se puede agregar un producto:

<img width="1752" height="767" alt="image" src="https://github.com/user-attachments/assets/8a5be5c9-25f7-469d-9ee5-e51c377c3465" />

Como resultado se obtiene:

<img width="497" height="403" alt="image" src="https://github.com/user-attachments/assets/95287fbb-0221-42c0-8c4f-7f2c42442cdf" />

Al ejecutar GET Show productos All para mostrar el listado como se muestra a continuación:

<img width="1761" height="271" alt="image" src="https://github.com/user-attachments/assets/f5c375d3-a129-4a32-bd86-920e4e06d20a" />

Se obtiene el listado correspondiente:

<img width="528" height="706" alt="image" src="https://github.com/user-attachments/assets/e7e30978-d3dc-4f1b-b6f3-8e56f1071084" />

Al ejecutar GET Show Product e incluir una de las id del listado anterior, como se muestra:

<img width="883" height="496" alt="image" src="https://github.com/user-attachments/assets/696b51d2-d210-4025-9560-7031938fdfa9" />

El resultado es un listado con la informacion solicitada:

<img width="572" height="346" alt="image" src="https://github.com/user-attachments/assets/bee967a0-aa30-4b80-83db-16f23a095e79" />

Para actualizar un producto se usa PUT Actualizar Producto, se utiliza la ID para seleccionar el producto y se agrega la informacion solicitada:

<img width="650" height="686" alt="image" src="https://github.com/user-attachments/assets/5ffd4d30-7cce-4d22-927b-dafd302ad4c9" />

Como respuesta, se obtienen los datos modificados:

<img width="612" height="432" alt="image" src="https://github.com/user-attachments/assets/ce2275fa-37ef-4c18-9794-b9ea57ab6197" />

Para eliminar se usa el metodo DELETE, con la ID adecuada:

<img width="988" height="398" alt="image" src="https://github.com/user-attachments/assets/7915ccab-de23-4709-b0f5-0bb4b25cce22" />

Como respuesta, se tiene:

<img width="622" height="328" alt="image" src="https://github.com/user-attachments/assets/092eea15-98e5-4491-83cd-2a3966317519" />

Si se presentan errores se tendra como respuesta un mensaje adecuadao segun el problema, por ejemplo:

<img width="516" height="196" alt="image" src="https://github.com/user-attachments/assets/827ba374-fd1f-448b-bb19-b05eba1417f5" />

o por ejemplo, la validación mediante pydantic:

<img width="596" height="360" alt="image" src="https://github.com/user-attachments/assets/3bd693d0-7038-4d6e-a423-b7f6b2763462" />

## Pruebas con Postman
Se recomienda realizar las pruebas en el siguiente orden:

1. Crear producto
2. Listar productos
3. Actualizar producto
4. Obtener producto por ID
5. Eliminar producto

Y si se han agregado productos previamente verificar que la id en la direccion es correcta respecto a las acciones de actualizar, obtener y eliminar.
