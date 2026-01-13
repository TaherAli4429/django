"""
Comprehensive System Test Script
Tests all major functionality of the Student Management System
"""
import os
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'student_management.settings')
django.setup()

from django.contrib.auth.models import User
from students.models import Student, Course
from django.db import connection

print("="*60)
print("STUDENT MANAGEMENT SYSTEM - COMPREHENSIVE TEST")
print("="*60)

# Test 1: Database Connection
print("\n✓ TEST 1: Database Connection")
try:
    with connection.cursor() as cursor:
        cursor.execute("SELECT 1")
    print("  ✅ Database connection successful")
except Exception as e:
    print(f"  ❌ Database connection failed: {e}")

# Test 2: Models
print("\n✓ TEST 2: Model Verification")
try:
    # Check Course model
    course_count = Course.objects.count()
    print(f"  ✅ Course model working - {course_count} courses found")
    
    # Check Student model
    student_count = Student.objects.count()
    print(f"  ✅ Student model working - {student_count} students found")
except Exception as e:
    print(f"  ❌ Model verification failed: {e}")

# Test 3: User Authentication
print("\n✓ TEST 3: User Authentication")
try:
    admin_user = User.objects.filter(username='admin').first()
    if admin_user:
        print(f"  ✅ Admin user exists: {admin_user.username} ({admin_user.email})")
    else:
        print("  ⚠️  Admin user not found")
    
    total_users = User.objects.count()
    print(f"  ✅ Total users: {total_users}")
except Exception as e:
    print(f"  ❌ User authentication test failed: {e}")

# Test 4: Sample Data
print("\n✓ TEST 4: Sample Data Verification")
try:
    # List all courses
    courses = Course.objects.all()
    print(f"  📚 Courses ({courses.count()}):")
    for course in courses[:5]:  # Show first 5
        student_count = course.student_set.count()
        print(f"     - {course.name}: {student_count} students")
    
    # List some students
    students = Student.objects.all()[:5]  # Show first 5
    print(f"  👨‍🎓 Recent Students ({Student.objects.count()} total):")
    for student in students:
        course_name = student.course.name if student.course else "No Course"
        print(f"     - {student.full_name} ({student.email}) - {course_name}, Age {student.age}")
except Exception as e:
    print(f"  ❌ Sample data verification failed: {e}")

# Test 5: URL Configuration
print("\n✓ TEST 5: URL Configuration")
try:
    from django.urls import resolve
    from students import views
    
    # Test critical URLs
    urls_to_test = [
        ('/', 'landing'),
        ('/dashboard/', 'dashboard'),
        ('/students/', 'student_list'),
        ('/students/add/', 'student_add'),
        ('/courses/', 'course_list'),
    ]
    
    for url, expected_name in urls_to_test:
        try:
            resolved = resolve(url)
            if resolved.url_name == expected_name:
                print(f"  ✅ {url} → {expected_name}")
            else:
                print(f"  ⚠️  {url} → {resolved.url_name} (expected: {expected_name})")
        except Exception as e:
            print(f"  ❌ {url} → Error: {e}")
except Exception as e:
    print(f"  ❌ URL configuration test failed: {e}")

# Test 6: Template Files
print("\n✓ TEST 6: Template Files")
import os
template_dir = os.path.join(os.path.dirname(__file__), 'templates')
required_templates = [
    'index.html',
    'dashboard.html',
    'students.html',
    'add-student.html',
    'edit-student.html',
    'courses.html'
]

for template in required_templates:
    template_path = os.path.join(template_dir, template)
    if os.path.exists(template_path):
        print(f"  ✅ {template}")
    else:
        print(f"  ❌ {template} - NOT FOUND")

# Test 7: Static Files
print("\n✓ TEST 7: Static Files")
static_dir = os.path.join(os.path.dirname(__file__), 'assets')
css_file = os.path.join(static_dir, 'css', 'style.css')

if os.path.exists(css_file):
    file_size = os.path.getsize(css_file)
    print(f"  ✅ CSS file exists ({file_size} bytes)")
else:
    print(f"  ❌ CSS file not found")

# Test 8: Database Tables
print("\n✓ TEST 8: Database Tables")
try:
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT name FROM sqlite_master 
            WHERE type='table' 
            ORDER BY name;
        """)
        tables = [row[0] for row in cursor.fetchall()]
        
        required_tables = ['students_student', 'students_course', 'auth_user']
        for table in required_tables:
            if table in tables:
                print(f"  ✅ Table: {table}")
            else:
                print(f"  ❌ Table missing: {table}")
except Exception as e:
    print(f"  ❌ Database table check failed: {e}")

# Final Summary
print("\n" + "="*60)
print("TEST SUMMARY")
print("="*60)
print(f"📊 Total Courses: {Course.objects.count()}")
print(f"👥 Total Students: {Student.objects.count()}")
print(f"🔐 Total Users: {User.objects.count()}")
print(f"🌐 Server: http://127.0.0.1:8000/")
print(f"👤 Login: admin / admin123")
print("="*60)
print("✅ System check complete!")
print("="*60)
