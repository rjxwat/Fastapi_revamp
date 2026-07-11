from fastapi import FastAPI, HTTPException

from pydantic import BaseModel, Field

app=FastAPI()
db={}

class CustomOne(BaseModel):
    pid: int = Field(...,gt=0)
    name : str =Field(...,min_length=3)



@app.get('/')
def opening():
    return "Maximize shareholder value"


@app.get("/users")
def get_user():
        return db


@app.post("/users")
def post_user(user:CustomOne):
    if user.pid in db: 
        return "This user already exists"
    db[user.pid]=user.name
    return "sucess"

@app.delete("/user/{pid}")
def delete_user(pid : int):
    if pid not in db: 
        raise HTTPException(status_code=404, detail="user not found")
    del db[pid]
    return "success"