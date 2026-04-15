from fastapi import APIRouter, status, HTTPException
from app.schemas.user import UserCreate
from app.services.user_service import create_user_service

router = APIRouter()

@router.post("/users", status_code=status.HTTP_201_CREATED)
async def create_user(user: UserCreate):
    try:
        new_user = await create_user_service(
            email=user.email,
            password=user.password,
            full_name=user.full_name
        )

        return {
            "message": "User created",
            "data": new_user
        }

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )