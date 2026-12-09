from fastapi import APIRouter, status

from schema import StudentCreate, StudentResponse
from service.student_service import StudentService


router = APIRouter(prefix="/students", tags=["Student"])

@router.get("/list")

def get_all_students():
    service = StudentService()
    return service.get_students()

@router.post("/student", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
def add_student(student: StudentCreate):
    service = StudentService()
    return service.add_student(student)
