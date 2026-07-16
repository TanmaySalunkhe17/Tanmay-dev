from fastapi import FastAPI
import mysql.connector
from mysql.connector import Error

app = FastAPI()

@app.get("/")
async def read_root():
    return {"Hello": "World"}

@app.get("/users")
async def read_users():
    return {"Tanmay"}

def get_connection():
    return mysql.connector.connect(
        host="192.168.29.62",
        user="Tanmay",
        password="1234",
        database="sakila"
    )

@app.get("/actors")
async def fetch_actors():
    conn = None
    cursor = None
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)  
        cursor.execute("SELECT * FROM Actor")
        rows = cursor.fetchall()
        return rows

    except Error as e:
        return {"error": str(e)}

    finally:
        if conn and conn.is_connected():
            if cursor:
                cursor.close()
            conn.close()
