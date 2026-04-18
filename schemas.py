from pydantic import BaseModel, EmailStr

class StudentBase(BaseModel):
    student_name: str
    email_id: EmailStr
    address: str
    phone_no: str
    department: str
    year: int

class StudentCreate(StudentBase):
    pass

class StudentResponse(StudentBase):
    id: int

    class Config:
        orm_mode = True
