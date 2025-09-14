from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from app.database import db
from app.models import UserCreate
from app.auth import hash_password, verify_password, create_access_token

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/register")
async def register_user(user: UserCreate):
    existing_user = await db["users"].find_one({"username": user.username})
    if existing_user:
        raise HTTPException(status_code=400, detail="Username already taken")

    hashed_pwd = hash_password(user.password)
    user_dict = user.model_dump()
    user_dict["password"] = hashed_pwd

    await db["users"].insert_one(user_dict)
    return {"message": "User registered successfully"}


@router.post("/login")
async def login_user(form_data: OAuth2PasswordRequestForm = Depends()):
    db_user = await db["users"].find_one({"username": form_data.username})
    if not db_user or not verify_password(form_data.password, db_user["password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({"sub": form_data.username})
    return {"access_token": token, "token_type": "bearer"}
