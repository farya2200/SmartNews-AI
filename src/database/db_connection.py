import sqlite3
from pathlib import Path


# Get the main project folder
BASE_DIR = Path(__file__).resolve().parents[2]

# Create data folder
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

# Database file location
DB_PATH = DATA_DIR / "news.db"


def get_connection():

    connection = sqlite3.connect(DB_PATH)

    connection.row_factory = sqlite3.Row

    return connection