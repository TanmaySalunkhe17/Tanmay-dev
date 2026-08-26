import oracledb
import os
from dotenv import load_dotenv

load_dotenv()

local_dsn = "tcps://db.freesql.com:2484/26ai_un3c1"
connection = oracledb.connect(
    user="TANMAYSALUNKHE856_SCHEMA_SWQYN",
    password="56ANMQO11NQXGA825KSL#V8YdJ3X91",
    dsn=local_dsn)

print("Successfully connected to Oracle Database")

cursor = connection.cursor()
for result in cursor.execute("SELECT * FROM programmer"):
    print(result)
