# Файл: main.py
from fastapi import FastAPI
from pydantic import BaseModel
from salimov import funcSalimov # Проверь, что здесь имя совпадает с def в salimov.py

app = FastAPI()

class VersionResponse(BaseModel):
    version: str

@app.get("/")
def root():
    return {"message": "Hello Gruppa320"}

@app.get("/version")
def version() -> VersionResponse:
    return VersionResponse(version="0.1.320.1")

# Шаг №7 из задания
@app.get("/funcFIO")
def get_funcSalimov(x: int, y: int):
    return {"result": funcSalimov(x, y)}