from sqlalchemy import Column, Integer, String
from database import Base

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    student_name = Column(String(100))
    email_id = Column(String(100), unique=True, index=True)
    address = Column(String(255))
    phone_no = Column(String(15))
    department = Column(String(50))
    year = Column(Integer)