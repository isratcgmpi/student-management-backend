from repository.student_repository import StudentRepository
from schema import StudentCreate, StudentResponse
from model.student import Student

class StudentService:
    def __init__(self):
        self.repository = StudentRepository()

    def get_students(self):
        students = self.repository.get_students()
        response_list = []
        for student in students:
            response_list.append(StudentResponse.model_validate(student))
        return response_list
    
    def add_student(self, student_create: StudentCreate):
        model = Student(**student_create.model_dump())
        db_object = self.repository.add_student(model)
        return StudentResponse.model_validate(db_object)
    def