from sqlalchemy import create_engine
from urllib.parse import quote_plus

DB_USERNAME = "postgres"
DB_PASSWORD = quote_plus("S@nkuu@291")
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "job_market_db"

DATABASE_URL = (
    f"postgresql://{DB_USERNAME}:"
    f"{DB_PASSWORD}@"
    f"{DB_HOST}:{DB_PORT}/"
    f"{DB_NAME}"
)

engine = create_engine(DATABASE_URL)

print("Database connection created successfully.")