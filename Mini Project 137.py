#College Admission System

# ---------------- Person ---------------- #
class Person:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def __str__(self):
        return f"{self.name}, Age: {self.age}, Gender: {self.gender}"


# ---------------- Department ---------------- #
class Department:
    def __init__(self, name, code):
        self.name = name
        self.code = code

    def __str__(self):
        return f"{self.name} ({self.code})"


# ---------------- Admission Form ---------------- #
class AdmissionForm:
    def __init__(self, student, documents):
        self.student = student  # aggregation: AdmissionForm has a Student
        self.documents = documents  # dictionary: {"ID Proof": True, "Marksheet": True}

    def verify_documents(self):
        # Return True if all documents are provided
        return all(self.documents.values())

    def __str__(self):
        status = "Verified" if self.verify_documents() else "Pending"
        return f"AdmissionForm for {self.student.name}: {status}"


# ---------------- Student ---------------- #
class Student(Person):
    def __init__(self, name, age, gender, student_id):
        super().__init__(name, age, gender)  # super() calls parent constructor
        self.student_id = student_id
        self.department = None  # aggregated Department

    def allocate_department(self, department):
        self.department = department

    def __str__(self):
        dept_name = self.department.name if self.department else "Not allocated"
        return f"Student({self.student_id}, {self.name}, Dept: {dept_name})"


# ---------------- Example Usage ---------------- #
if __name__ == "__main__":
    # Departments
    cs_dept = Department("Computer Science", "CS")
    mech_dept = Department("Mechanical", "ME")

    # Students
    student1 = Student("Alice", 18, "Female", "S001")
    student2 = Student("Bob", 19, "Male", "S002")

    # Admission Forms
    form1 = AdmissionForm(student1, {"ID Proof": True, "Marksheets": True, "Photo": True})
    form2 = AdmissionForm(student2, {"ID Proof": True, "Marksheets": False, "Photo": True})

    # Verify documents and allocate department
    if form1.verify_documents():
        student1.allocate_department(cs_dept)

    if form2.verify_documents():
        student2.allocate_department(mech_dept)

    # Display results
    print(form1)
    print(student1)

    print(form2)
    print(student2)
    print(f"Total Students: 2")