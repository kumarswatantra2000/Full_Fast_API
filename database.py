from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# DATABASE_URL = "mysql+pymysql://root:password@localhost/student_db"
# engine = create_engine(DATABASE_URL)
# SessionLocal = sessionmaker(bind=engine)

# SQLite Connection (Added for quick start/testing)
DATABASE_URL = "sqlite:///./student.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
