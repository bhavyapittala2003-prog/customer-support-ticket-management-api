
from sqlalchemy import create_engine, URL
from sqlalchemy.orm import declarative_base, sessionmaker

database_url = URL.create(
    drivername="mysql+pymysql",
    username="root",
    password="@9014855413",
    host="localhost",
    port=3306,
    database="customer_support_db",
)

engine = create_engine(database_url,echo=True,pool_pre_ping=True)

SessionLocal = sessionmaker(autocommit=False,autoflush=False,bind=engine)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
