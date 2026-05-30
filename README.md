device_systems API

API REST para gestion de usuarios con FastAPI.

Estructura del proyecto

device_systems/
|__ app/
|   |__ main.py
|   |__ schemas/
|   |   |__ user_schema.py
|   |__ routes/
|       |__ user_routes.py
|__ images/
|   |__ arrancando_servidor.png
|   |__ swagger_ui.png
|   |__ get_users.png
|   |__ get_user_by_id.png
|   |__ post_users.png
|   |__ error_validacion.png
|   |__ error_duplicado.png
|__ requirements.txt
|__ README.md

Instalacion

pip install -r requirements.txt

Ejecucion

python -m uvicorn app.main:app --reload

Documentacion

http://127.0.0.1:8000/docs

Endpoints

GET    /users                lista todos los usuarios
GET    /users?role=admin     filtra por rol
GET    /users?is_active=true filtra por estado
GET    /users/{user_id}      obtiene usuario por id
POST   /users                crea un nuevo usuario

Capturas de Swagger UI

![swagger_ui](images/swagger_ui.png)

Evidencia GET /users

![get_users](images/get_users.png)

Evidencia GET /users/{user_id}

![get_user_by_id](images/get_user_by_id.png)

Evidencia POST /users

![post_users](images/post_users.png)

Evidencia validaciones y errores

![error_validacion](images/error_validacion.png)

![error_duplicado](images/error_duplicado.png)

Reflexion

FastAPI permite construir APIs REST de forma rapida y ordenada. La integracion con Pydantic hace que la validacion de datos sea automatica, sin necesidad de escribir logica extra. Los path parameters y query parameters se declaran como argumentos de funcion normales, lo que hace el codigo limpio y facil de leer. El sistema de tipos de Python se convierte en documentacion viva a traves del Swagger UI, que se genera automaticamente y permite probar todos los endpoints desde el navegador sin herramientas externas. En conjunto, FastAPI es una herramienta solida para construir APIs mantenibles, documentadas y listas para produccion.
