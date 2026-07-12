from fastapi import FastAPI, HTTPException, APIRouter
from model import CustomOne
from database_service import db

router=APIRouter()




@router.get('/')
def opening():
    return "Maximize shareholder value"


@router.get("/users")
def get_user():
        return db


@router.post("/users")
def post_user(user:CustomOne):
    if user.pid in db: 
        raise HTTPException(status_code=409,detail=f"User already existing with pid {user.pid}")
    db[user.pid]=user.model_dump()
    return "sucess"

@router.delete("/users/{pid}")
def delete_user(pid : int):
    if pid not in db: 
        raise HTTPException(status_code=404, detail="user not found")
    del db[pid]
    return "success"

@router.put("/users/{pid}")
def update_user(pid:int ,user:CustomOne):
    if pid != user.pid:
        raise HTTPException(
        status_code=400,
        detail="PID in URL and request body must match.")
    if pid not in db: 
          raise HTTPException(status_code=404,detail="users does not exist")
    db[user.pid]=user.model_dump()
    return "updated successfully"