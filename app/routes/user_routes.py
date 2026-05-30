from fastapi import APIRouter, HTTPException, Response
from typing import Optional, List

from app.schemas.user_schema import UserCreate, UserResponse, UserCreatedResponse, RoleEnum

fake_db: List[dict] = [
    {"id": 1, "name": "Carlos Mendez", "email": "carlos@gmail.com", "role": "admin", "is_active": True},
    {"id": 2, "name": "Ana Torres", "email": "ana@gmail.com", "role": "support", "is_active": True},
    {"id": 3, "name": "Luis Gomez", "email": "luis@gmail.com", "role": "user", "is_active": False},
    {"id": 4, "name": "Maria Rios", "email": "maria@gmail.com", "role": "user", "is_active": True},
]

id_counter = 5

router = APIRouter(
    prefix="/users",
    tags=["users"],
)


@router.get("", response_model=List[UserResponse])
def get_users(
    response: Response,
    role: Optional[RoleEnum] = None,
    is_active: Optional[bool] = None,
):
    response.headers["X-App-Name"] = "device_systems"
    response.headers["X-API-Version"] = "1.0"

    resultado = fake_db

    if role is not None:
        resultado = [u for u in resultado if u["role"] == role.value]

    if is_active is not None:
        resultado = [u for u in resultado if u["is_active"] == is_active]

    return resultado


@router.get("/{user_id}", response_model=UserResponse)
def get_user_by_id(user_id: int, response: Response):
    response.headers["X-App-Name"] = "device_systems"
    response.headers["X-API-Version"] = "1.0"

    for user in fake_db:
        if user["id"] == user_id:
            return user

    raise HTTPException(status_code=404, detail="usuario no encontrado")


@router.post("", response_model=UserCreatedResponse, status_code=201)
def create_user(user_data: UserCreate, response: Response):
    global id_counter

    response.headers["X-App-Name"] = "device_systems"
    response.headers["X-API-Version"] = "1.0"

    for existing in fake_db:
        if existing["email"] == user_data.email.lower().strip():
            raise HTTPException(status_code=400, detail="el correo ya esta registrado")

    nuevo = {
        "id": id_counter,
        "name": user_data.name,
        "email": user_data.email.lower().strip(),
        "role": user_data.role.value,
        "is_active": user_data.is_active,
    }

    fake_db.append(nuevo)
    id_counter += 1

    return {"message": "usuario creado", "user": nuevo}