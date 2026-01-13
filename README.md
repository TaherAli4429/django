# Student Management System 🎓

A modern, full-featured **Django-based Student Management System** with a beautiful dark-themed UI, complete with student and course management capabilities.

---

## ✨ Features

### 🔐 Authentication System
- ✅ User Registration & Login
- ✅ Secure Password Management
- ✅ Session-based Authentication
- ✅ Login with Email or Username

### 👨‍🎓 Student Management
- ✅ Add New Students
- ✅ View All Students
- ✅ Edit Student Information
- ✅ Delete Students
- ✅ Search Students (by name, email, or course)
- ✅ Student Count Dashboard

### 📚 Course Management
- ✅ Add New Courses
- ✅ View All Courses
- ✅ Delete Courses
- ✅ Search Courses
- ✅ Student Enrollment Tracking

### 🎨 Modern UI/UX
- ✅ Dark Theme with Glass Morphism Effects
- ✅ Responsive Design (Mobile, Tablet, Desktop)
- ✅ Animated Buttons & Cards
- ✅ Professional Typography
- ✅ Bootstrap 5 Integration
- ✅ Bootstrap Icons

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+ installed
- Virtual environment (included)

### Installation & Setup

1. **Navigate to Project Directory**
   ```bash
   cd C:\Users\Dell\Desktop\Student_Management_System
   ```

2. **Activate Virtual Environment**
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

3. **Run the Server**
   ```bash
   python manage.py runserver
   ```

4. **Access the Application**
   - Open your browser and go to: **http://127.0.0.1:8000/**

---

## 🔑 Login Credentials

**Admin Account:**
- **Username:** `admin`
- **Password:** `admin123`

---

## 📊 Current Database Statistics

- **Total Courses:** 8
- **Total Students:** 16
- **Total Users:** 1

### Sample Courses
1. Computer Science
2. Mathematics
3. Physics
4. Chemistry
5. Biology
6. English Literature
7. Business Administration
8. Mechanical Engineering

### Sample Students
- John Smith (john.smith@example.com) - Computer Science, Age 20
- Emma Johnson (emma.johnson@example.com) - Computer Science, Age 22
- Michael Williams (michael.w@example.com) - Mathematics, Age 21
- Sophia Brown (sophia.brown@example.com) - Mathematics, Age 19
- James Davis (james.davis@example.com) - Physics, Age 23
- ...and 10 more students!

---

## 📁 Project Structure

```
Student_Management_System/
│
├── .venv/                          # Virtual Environment
├── assets/                         # Static Files
│   ├── css/
│   │   └── style.css              # Main Stylesheet (32KB)
│   └── images/
│
├── student_management/             # Main Project Settings
│   ├── __init__.py
│   ├── settings.py                # Django Settings
│   ├── urls.py                    # Main URL Configuration
│   ├── wsgi.py
│   └── asgi.py
│
├── students/                       # Students App
│   ├── __init__.py
│   ├── admin.py                   # Django Admin Configuration
│   ├── apps.py
│   ├── models.py                  # Student & Course Models
│   ├── views.py                   # All View Functions
│   ├── urls.py                    # App URL Patterns
│   ├── forms.py                   # Django Forms
│   └── tests.py
│
├── templates/                      # HTML Templates
│   ├── index.html                 # Landing Page (Login/Signup)
│   ├── dashboard.html             # Main Dashboard
│   ├── students.html              # Student List View
│   ├── add-student.html           # Add Student Form
│   ├── edit-student.html          # Edit Student Form
│   ├── courses.html               # Course Management
│   └── base.html                  # Base Template (if exists)
│
├── db.sqlite3                      # SQLite Database
├── manage.py                       # Django Management Script
├── requirements.txt                # Python Dependencies
├── add_dummy_data.py              # Script to Add Dummy Data
└── test_system.py                 # System Test Script
```

---

## 🛠️ Technology Stack

### Backend
- **Framework:** Django 5.0.1
- **Database:** SQLite3
- **Language:** Python 3.13.2

### Frontend
- **CSS Framework:** Bootstrap 5.3.0
- **Icons:** Bootstrap Icons 1.11.0
- **Fonts:** Google Fonts (Inter, Poppins)
- **Custom CSS:** Glass Morphism, Animations

### Forms & Validation
- Django ModelForms
- Client-side Validation
- Server-side Validation

---

## 📋 Available Pages

| Page | URL | Description | Auth Required |
|------|-----|-------------|---------------|
| Landing Page | `/` | Login/Signup | No |
| Dashboard | `/dashboard/` | Statistics & Recent Students | Yes |
| Students List | `/students/` | View All Students | Yes |
| Add Student | `/students/add/` | Add New Student | Yes |
| Edit Student | `/students/edit/<id>/` | Edit Student Info | Yes |
| Courses | `/courses/` | Manage Courses | Yes |
| Logout | `/logout/` | Logout User | Yes |

---

## 🧪 Testing the System

Run the comprehensive test script:

```bash
python test_system.py
```

This will verify:
- ✅ Database Connection
- ✅ Model Functionality
- ✅ User Authentication
- ✅ Sample Data
- ✅ URL Configuration
- ✅ Template Files
- ✅ Static Files
- ✅ Database Tables

---

## 🎯 Key Features Explained

### 1. Dashboard
- **Statistics Cards:** Total Students, Total Courses
- **Recent Students Table:** Shows the 5 most recently added students
- **Quick Actions:** Navigate to Students, Courses, Add Student

### 2. Student Management
- **List View:** Displays all students with pagination
- **Search:** Search by name, email, or course
- **CRUD Operations:** Create, Read, Update, Delete students
- **Student Info:** Name, Email, Age, Course, Registration Date

### 3. Course Management
- **Add Courses:** Quick form to add new courses
- **Course List:** View all available courses
- **Student Count:** See how many students are enrolled in each course
- **Delete Courses:** Remove courses (students are unassigned)

### 4. Authentication
- **Secure Login:** Email or username + password
- **Registration:** Create new user accounts
- **Session Management:** Automatic logout on browser close
- **Protected Routes:** Login required for dashboard and management pages

---

## 🔄 Database Management

### Add More Dummy Data
```bash
python add_dummy_data.py
```

### Reset Database
```bash
# Delete the database
Remove-Item db.sqlite3

# Recreate migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Add dummy data
python add_dummy_data.py
```

### Access Django Admin Panel
```
URL: http://127.0.0.1:8000/admin/
Username: admin
Password: admin123
```

---

## 🎨 UI/UX Highlights

### Design Features
- ✨ **Glass Morphism Effects:** Translucent cards with blur effects
- 🌈 **Gradient Text:** Beautiful color gradients on headings
- 🎭 **Animated Buttons:** Hover effects with neon glow
- 📱 **Responsive Layout:** Works on all screen sizes
- 🌙 **Dark Theme:** Modern dark color scheme
- 💫 **Smooth Animations:** CSS-only transitions

### Color Scheme
- **Primary Background:** `#0f172a` (Slate Dark)
- **Secondary Background:** `#1e293b` (Slate)
- **Accent Blue:** `#3b82f6` (Bright Blue)
- **Accent Cyan:** `#06b6d4` (Cyan)
- **Glass Cards:** `rgba(255,255,255,0.95)` (White with transparency)

---

## 📝 Common Operations

### Add a New Student
1. Login to the system
2. Click "Add Student" in the sidebar
3. Fill in: Full Name, Email, Age, Course
4. Click "Add Student" button
5. Redirected to Students List

### Edit a Student
1. Go to Students List
2. Click the blue Edit icon next to a student
3. Modify the information
4. Click "Update Student"

### Delete a Student
1. Go to Students List
2. Click the red Delete icon next to a student
3. Confirm the deletion (POST request)

### Search for Students
1. Go to Students List
2. Use the search bar at the top
3. Type name, email, or course name
4. Results filter automatically

---

## 🐛 Troubleshooting

### Server Won't Start
```bash
# Check if Python is in PATH
python --version

# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# Try running again
python manage.py runserver
```

### Static Files Not Loading
```bash
# Collect static files
python manage.py collectstatic

# Check STATIC_URL in settings.py
# Should be: STATIC_URL = '/static/'
```

### Database Errors
```bash
# Reset migrations
python manage.py migrate --run-syncdb

# Or delete db.sqlite3 and recreate
```

### Import Errors
```bash
# Reinstall dependencies
pip install -r requirements.txt
```

---

## 📦 Dependencies

From `requirements.txt`:
```
Django==5.0.1
sqlparse>=0.4.0
asgiref>=3.0
```

---

## 🚧 Future Enhancements (Ideas)

- [ ] Student Profile Pictures
- [ ] Attendance Tracking
- [ ] Grade Management
- [ ] Email Notifications
- [ ] Export to PDF/Excel
- [ ] Advanced Filtering
- [ ] Multi-language Support
- [ ] Mobile App (React Native)
- [ ] REST API (Django REST Framework)

---

## 👨‍💻 Development

### Run in Development Mode
```bash
python manage.py runserver
```

### Run Tests (if test cases are added)
```bash
python manage.py test
```

### Create New Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

---

## 📄 License

This project is for educational purposes.

---

## 🎉 Conclusion

Your Student Management System is **fully functional** and ready to use! 🚀

- ✅ Database initialized with 16 students and 8 courses
- ✅ Server running at http://127.0.0.1:8000/
- ✅ Admin account ready (admin/admin123)
- ✅ All features working perfectly
- ✅ Beautiful, modern UI
- ✅ Fully tested and verified

**Enjoy managing your students! 🎓**

---

*Last Updated: January 12, 2026*
