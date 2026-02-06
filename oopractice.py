# Importing regular expressions for the bonus part
import re

# --------------------------
# Part 1: Class Definition
# --------------------------
class Student:
    def __init__(self, name, email, grades=None):
        """
        Initialize a Student object with name, email, and optional grades list.
        """
        self.name = name
        self.email = email
        self.grades = grades if grades is not None else []

    def add_grade(self, grade):
        """
        Adds a grade to the grades list.
        """
        self.grades.append(grade)

    def average_grade(self):
        """
        Returns the average of all grades. Returns 0 if no grades exist.
        """
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

    def display_info(self):
        """
        Prints the student's name, email, and grades.
        """
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Grades: {self.grades}")
        print(f"Average Grade: {self.average_grade():.2f}")
        print("-" * 30)

    def grades_tuple(self):
        """
        Returns the grades as a tuple.
        """
        return tuple(self.grades)


# --------------------------
# Part 2: Working with Objects
# --------------------------
# Create 3 student objects with different data
student1 = Student("Alice", "alice@example.com", [85, 92])
student2 = Student("Bob", "bob@example.com", [78, 88])
student3 = Student("Charlie", "charlie@example.com", [90, 95])

# Add 2 new grades to each student
student1.add_grade(87)
student1.add_grade(93)

student2.add_grade(82)
student2.add_grade(91)

student3.add_grade(88)
student3.add_grade(97)

# Display info and average for each student
students = [student1, student2, student3]
for student in students:
    student.display_info()


# --------------------------
# Part 3: Dictionary & Set Integration
# --------------------------
# Create a dictionary mapping emails to Student objects
student_dict = {student.email: student for student in students}

def get_student_by_email(email):
    """
    Retrieve a student object from the dictionary safely using .get().
    """
    student = student_dict.get(email)
    if student:
        return student
    else:
        print(f"No student found with email: {email}")
        return None

# Demonstrate dictionary retrieval
print(get_student_by_email("bob@example.com").name)
print(get_student_by_email("nonexistent@example.com"))

# Create a set of all unique grades across all students
unique_grades = set()
for student in students:
    unique_grades.update(student.grades)
print(f"Unique Grades Across All Students: {unique_grades}")


# --------------------------
# Part 4: Tuple Practice
# --------------------------
# Demonstrate grades as tuples
for student in students:
    grades_tup = student.grades_tuple()
    print(f"{student.name}'s grades as tuple: {grades_tup}")
    # Attempt to change a tuple value
    try:
        grades_tup[0] = 100
    except TypeError:
        print("Cannot modify tuple! Tuples are immutable.")
    print("-" * 30)


# --------------------------
# Part 5: List Operations
# --------------------------
for student in students:
    # Remove the last grade
    last_grade = student.grades.pop()
    print(f"Removed last grade {last_grade} from {student.name}")
    # Access first and last grade
    if student.grades:  # Ensure there are grades left
        print(f"First grade: {student.grades[0]}, Last grade: {student.grades[-1]}")
    else:
        print(f"{student.name} has no grades left.")
    # Number of grades
    print(f"Number of grades: {len(student.grades)}")
    print("-" * 30)


# --------------------------
# Part 6: Bonus (Optional)
# --------------------------
# Email validation using regex
email_pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
for student in students:
    if re.match(email_pattern, student.email):
        print(f"{student.email} is valid")
    else:
        print(f"{student.email} is invalid")

# Count how many grades are above 90 across all students
high_grades_count = sum(1 for student in students for grade in student.grades if grade > 90)
print(f"Number of grades above 90: {high_grades_count}")