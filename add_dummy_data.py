import os
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'student_management.settings')
django.setup()

from students.models import Student, Course

# Create dummy courses
courses_data = [
    'Computer Science',
    'Mathematics',
    'Physics',
    'Chemistry',
    'Biology',
    'English Literature',
    'Business Administration',
    'Mechanical Engineering'
]

print("Creating courses...")
courses = []
for course_name in courses_data:
    course, created = Course.objects.ge66t_or_create(name=course_name)
    courses.append(course)
    if created:
        print(f"  ✓ Created: {course_name}")
    else:
        print(f"  - Already exists: {course_name}")

# Create dummy students
students_data = [
    {'full_name': 'John Smith', 'email': 'john.smith@example.com', 'age': 20, 'course': courses[0]},
    {'full_name': 'Emma Johnson', 'email': 'emma.johnson@example.com', 'age': 22, 'course': courses[0]},
    {'full_name': 'Michael Williams', 'email': 'michael.w@example.com', 'age': 21, 'course': courses[1]},
    {'full_name': 'Sophia Brown', 'email': 'sophia.brown@example.com', 'age': 19, 'course': courses[1]},
    {'full_name': 'James Davis', 'email': 'james.davis@example.com', 'age': 23, 'course': courses[2]},
    {'full_name': 'Olivia Martinez', 'email': 'olivia.m@example.com', 'age': 20, 'course': courses[2]},
    {'full_name': 'William Garcia', 'email': '+will.garcia@example.com', 'age': 22, 'course': courses[3]},
    {'full_name': 'Ava Rodriguez', 'email': 'ava.rodriguez@example.com', 'age': 21, 'course': courses[3]},
    {'full_name': 'Benjamin Wilson', 'email': 'ben.wilson@example.com', 'age': 24, 'course': courses[4]},
    {'full_name': 'Isabella Anderson', 'email': 'isabella.a@example.com', 'age': 19, 'course': courses[4]},
    {'full_name': 'Lucas Thomas', 'email': 'lucas.thomas@example.com', 'age': 20, 'course': courses[5]},
    {'full_name': 'Mia Taylor', 'email': 'mia.taylor@example.com', 'age': 22, 'course': courses[5]},
    {'full_name': 'Henry Moore', 'email': 'henry.moore@example.com', 'age': 21, 'course': courses[6]},
    {'full_name': 'Charlotte Jackson', 'email': 'charlotte.j@example.com', 'age': 23, 'course': courses[6]},
    {'full_name': 'Alexander Lee', 'email': 'alex.lee@example.com', 'age': 20, 'course': courses[7]},
]

print("\nCreating students...")
for student_data in students_data:
    student, created = Student.objects.get_or_create(
        email=student_data['email'],
        defaults={
            'full_name': student_data['full_name'],
            'age': student_data['age'],
            'course': student_data['course']
        }
    )
    if created:
        print(f"  ✓ Created: {student_data['full_name']} - {student_data['email']}")
    else:
        print(f"  - Already exists: {student_data['full_name']}")

print("\n" + "="*50)
print("Summary:")
print(f"Total Courses: {Course.objects.count()}")
print(f"Total Students: {Student.objects.count()}")
print("="*50)
print("\nDummy data added successfully! 🎉")
