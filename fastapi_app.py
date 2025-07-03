from fastapi import FastAPI
from pydantic import BaseModel
import mysql.connector

app = FastAPI()

class Pet(BaseModel):
    name: str
    species: str
    age: int

def get_db():
    return mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "2002",
    database = "petdiary"
)

@app.post("/add-pet/")
def add_pet(pet:Pet):
    db = get_db()
    cursor = db.cursor()
    cursor.execute("INSERT INTO pets(name, species, age) VALUES(%s, %s, %s)", (pet.name, pet.species, pet.age))
    db.commit()
    db.close()
    return{"message": "Pet added!"}

@app.get("/pets/")
def get_pet():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT name, species, age FROM pets")
    result = cursor.fetchall()
    db.close()
    return[{"name": r[0], "species": r[1], "age": r[2]} for r in result] 