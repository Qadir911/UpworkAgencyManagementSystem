import app
from app import app
import os
from dotenv import load_dotenv

from dotenv import load_dotenv
load_dotenv(dotenv_path="./.env")

if __name__ == "__main__":
    app.run(host = "localhost",port = os.getenv("APP_PORT",0),debug=True)