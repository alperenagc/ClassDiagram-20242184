import unittest

# Student Implementation Class
class Student:
    def __init__(self, name: str, student_id: str, gpa: float = 0.0):
        self.name = name
        self.student_id = student_id
        self.gpa = gpa
        self.courses = []

    def add_course(self, course_name: str):
        """Adds a new course to the student's course list."""
        self.courses.append(course_name)


# Test Case Implementation
class TestStudentImplementation(unittest.TestCase):

    def test_student_initialization_and_add_course(self):
        # 1. Arrange: Create a Student instance with ID 20242184
        student = Student(name="Alperen Agca", student_id="20242184", gpa=3.45)

        # 2. Act: Add a course to the student's course list
        student.add_course("Software Engineering")

        # 3. Assert: Verify attributes and course list state
        self.assertEqual(student.name, "Alperen Agca")
        self.assertEqual(student.student_id, "20242184")
        self.assertEqual(student.gpa, 3.45)
        self.assertIn("Software Engineering", student.courses)
        self.assertEqual(len(student.courses), 1)


if __name__ == "__main__":
    unittest.main()
