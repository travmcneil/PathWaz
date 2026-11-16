import urllib.parse
import pyodbc
from sqlalchemy import create_engine, text
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# SQLALCHEMY_DATABASE_URL ="(localdb)\mssqllocaldb\path_waz"

SERVER = r"(localdb)\mssqllocaldb"
DATABASE_NAME = "path_waz"
DRIVER = "ODBC Driver 17 for SQL Server" # Or "ODBC Driver 18 for SQL Server"
connection_url = (
    f"mssql+pyodbc://@{SERVER}/{DATABASE_NAME}"
    f"?driver={DRIVER.replace(' ', '+')}"
    f"&trusted_connection=yes"
)
engine = create_engine(connection_url, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

class Base(DeclarativeBase):
    pass

def get_db():
    with SessionLocal() as db:
        yield db



# def get_sql_server_driver() -> str:
#     """Automatically selects the latest installed SQL Server ODBC driver."""
#     drivers = [
#         d
#         for d in pyodbc.drivers()
#         if "SQL Server" in d and "ODBC Driver" in d
#     ]
#     if not drivers:
#         raise RuntimeError(
#             "No Microsoft ODBC Driver for SQL Server found. "
#             "Please install 'ODBC Driver 17 for SQL Server' or newer."
#         )
#     # Sort descending to grab the newest version (e.g., 18 over 17)
#     return sorted(drivers, reverse=True)[0]


# def build_connection_url(db_name: str, driver: str) -> str:
#     """Builds a properly escaped SQLAlchemy connection URL for LocalDB."""
#     params = urllib.parse.quote_plus(
#         f"DRIVER={{{driver}}};"
#         f"SERVER={SERVER};"
#         f"DATABASE={db_name};"
#         "Trusted_Connection=yes;"
#     )
#     return f"mssql+pyodbc:///?odbc_connect={params}"


# def ensure_database_exists(db_name: str, driver: str) -> None:
#     """Connects to master and creates the target database if it doesn't exist."""
#     master_url = build_connection_url("master", driver)
#     master_engine = create_engine(master_url, isolation_level="AUTOCOMMIT")

#     with master_engine.connect() as conn:
#         query = text("SELECT name FROM sys.databases WHERE name = :db_name")
#         exists = conn.execute(query, {"db_name": db_name}).scalar()

#         if not exists:
#             conn.execute(text(f"CREATE DATABASE [{db_name}]"))
#             print(f"Created database '{db_name}' on {SERVER}.")

#     master_engine.dispose()


# # --- Initialization ---
# DRIVER = get_sql_server_driver()
# ensure_database_exists(DATABASE_NAME, DRIVER)

# DATABASE_URL = build_connection_url(DATABASE_NAME, DRIVER)
# engine = create_engine(DATABASE_URL)

# SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
# Base = declarative_base()


# def get_db():
#     """Dependency/helper for yielding a database session."""
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()
