import mysql.connector
import os
from dotenv import load_dotenv
import traceback

load_dotenv() 

def get_db_connection():
    try:
        
        print("Attempting DB connection...")
        conn = mysql.connector.connect(
            host=os.environ.get("DB_HOST"),
            port=int(os.environ.get("DB_PORT")),
            user=os.environ.get("DB_USER"),
            password=os.environ.get("DB_PASS"),
            database=os.environ.get("DB_NAME")
            ,use_pure=True
        )
        print("Connection object received:", conn)
        return conn
    except Exception as e:
        print(e)
        traceback.print_exc()
