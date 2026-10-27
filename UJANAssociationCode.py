class Teacher:
    pass

class Student:
    def __init__(self, teacher):
        self.teacher = teacher

t = Teacher()
s = Student(t)
print("The student has a teacher.")

#The student is connected to a teacher through the teacher attribute. Both objects can exist independently.
