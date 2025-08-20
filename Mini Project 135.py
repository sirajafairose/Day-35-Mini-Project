#Online Exam Portal

from abc import ABC, abstractmethod


# ---------------- Abstract User ---------------- #
class User(ABC):
    def __init__(self, username):
        self.username = username

    @abstractmethod
    def role(self):
        pass


# ---------------- Student ---------------- #
class Student(User):
    def __init__(self, username):
        super().__init__(username)
        self.scores = {}

    def role(self):
        return "Student"

    def take_exam(self, exam):
        print(f"\n{self.username} is taking exam: {exam.title}")
        score = 0
        for idx, q in enumerate(exam.questions, start=1):
            print(f"\nQ{idx}. {q.text}")
            for i, opt in enumerate(q.options, start=1):
                print(f"  {i}. {opt}")

            # For demo, auto-select option 1
            answer = 1  
            print(f"Selected: {answer}")

            if q.check_answer(answer):
                score += 1

        self.scores[exam.title] = score
        print(f"Exam Completed! Score: {score}/{len(exam.questions)}")

    def view_results(self):
        print(f"\nResults for {self.username}:")
        for exam, score in self.scores.items():
            print(f" - {exam}: {score} points")


# ---------------- Admin ---------------- #
class Admin(User):
    def role(self):
        return "Admin"

    def create_exam(self, title):
        return Exam(title)

    def add_question(self, exam, text, options, correct_option):
        q = Question(text, options, correct_option)
        exam.add_question(q)


# ---------------- Question ---------------- #
class Question:
    def __init__(self, text, options, correct_option):
        self.text = text
        self.options = options
        self.__correct_option = correct_option  # encapsulated (private)

    def check_answer(self, selected_option):
        return selected_option == self.__correct_option


# ---------------- Exam ---------------- #
class Exam:
    def __init__(self, title):
        self.title = title
        self.questions = []

    def add_question(self, question):
        self.questions.append(question)

    def __str__(self):
        return f"Exam({self.title}, Questions: {len(self.questions)})"


# ---------------- Example Usage ---------------- #
if __name__ == "__main__":
    # Admin creates exam
    admin = Admin("Mr. Smith")
    exam1 = admin.create_exam("Math Test")

    # Add questions
    admin.add_question(exam1, "2 + 2 = ?", ["3", "4", "5"], 2)
    admin.add_question(exam1, "5 * 3 = ?", ["15", "20", "25"], 1)

    print(exam1)

    # Student takes exam
    student = Student("Alice")
    student.take_exam(exam1)
    student.view_results()
