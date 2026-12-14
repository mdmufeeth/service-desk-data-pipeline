
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

# Load database credentials from .env
load_dotenv()

host = os.getenv("DB_HOST")
port = os.getenv("DB_PORT")
database = os.getenv("DB_NAME")
username = os.getenv("DB_USER")
password = os.getenv("DB_PASSWORD")

# Create database connection
connection_url = (
    f"mysql+pymysql://{username}:{password}"
    f"@{host}:{port}/{database}"
)

engine = create_engine(connection_url)

# Test the connection
try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT VERSION()"))
        print("Connected successfully!")
        print("MySQL version:", result.scalar())
except Exception as error:
    print("Connection failed:", error)
