import os
import pandas as pd

from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

# 1. Load database credentials from .env
load_dotenv()

# 2. Read the cleaned CSV
df = pd.read_csv("data/processed/cleaned_tickets.csv")

print("Records to load:", len(df))

# 3. Create the MySQL connection
connection_url = URL.create(
    drivername="mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(connection_url)

try:
    # 4. Test the database connection
    with engine.connect() as connection:
        print("\nMySQL connection successful!")

    # 5. Load the DataFrame into MySQL
    df.to_sql(
        name="service_tickets",
        con=engine,
        if_exists="replace",
        index=False,
        chunksize=1000
    )

    print("Data loaded into MySQL successfully!")

    # 6. Verify the number of records in MySQL
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT COUNT(*) FROM service_tickets")
        )
        print("Records in MySQL:", result.scalar())

finally:
    engine.dispose()
