# database/connection.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import os
from database.models import Base
from sqlalchemy.exc import OperationalError
from sqlalchemy import text

# Local SQLite
sqlite_url = os.getenv("SQLITE_URL", "sqlite:///local.db")
sqlite_engine = create_engine(sqlite_url, echo=False)
SQLiteSession = sessionmaker(bind=sqlite_engine)

# MySQL
mysql_url = os.getenv("MYSQL_URL", "mysql+pymysql://root:@localhost/surfapp")
mysql_engine = create_engine(mysql_url, echo=False)
MySQLSession = sessionmaker(bind=mysql_engine)

# Create tables in both databases
Base.metadata.create_all(sqlite_engine)
Base.metadata.create_all(mysql_engine)

def check_sqlite():
    try:
        conn = sqlite_engine.connect()
        conn.close()
        return True
    except Exception:
        return False

def check_mysql():
    try:
        conn = mysql_engine.connect()
        conn.close()
        return True
    except Exception:
        return False
    
# Utility: check DB connection

def check_db_connection(engine):
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return "green"
    except OperationalError:
        return "red"