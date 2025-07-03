from flask import Flask, request, jsonify
import mysql.connector

app = Flask(__name__)

def get_db():
    return mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "2002",
    database = "petdiary"
)

@app.route("/add-pet", methods=["POST"])
def add_pet():
    data = request.json
    db = get_db()
    cursor = db.cursor()
    cursor.execute("INSERT INTO pets(name, species, age) VALUES(%s, %s, %s)"(data["name"], data["species"], data["age"]))
    db.commit()
    db.close()
    return jsonify({"message":"Pet added!"})

@app.route("/pets", methods=["GETS"])
def get_pet():
    db = get_db()
    cursor = db.cursor()
    cursor.execute("SELECT name, species, age FROM pets")
    result = cursor.fetchall()
    db.close()
    return jsonify([{"name": r[0], "species": r[1], "age": r[2]} for r in result])