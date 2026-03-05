class Person:
  
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_details(self):
      
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")

class Student(Person):
   
    def __init__(self, name, age, student_id):
        super().__init__(name, age)
        self.student_id = student_id

    def display_details(self):
       
        super().display_details()
        print(f"Student ID: {self.student_id}")

class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def display_details(self):
     
        super().display_details()
        print(f"Subject: {self.subject}")



student1 = Student("Alice", 16, "S12345")
print("Student Details:")
student1.display_details()
print("-" * 20)

teacher1 = Teacher("Mr.john", 45, "Mathematics")
print("Teacher Details:")
teacher1.display_details()
print("-" * 20)
