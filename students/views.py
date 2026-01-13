from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.contrib.auth.models import User
from .models import Student, Course, Notification
from .forms import StudentForm, CourseForm, LoginForm, SignUpForm


def landing_page(request):
    """Landing page with login/signup"""
    total_students = Student.objects.count()
    total_courses = Course.objects.count()
    context = {
        'total_students': total_students,
        'total_courses': total_courses,
    }
    return render(request, 'index.html', context)


def user_login(request):
    """Handle user login"""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        # Try to authenticate with username first
        user = authenticate(request, username=username, password=password)
        
        # If authentication fails, try with email as username
        if user is None:
            try:
                from django.contrib.auth.models import User
                user_obj = User.objects.get(email=username)
                user = authenticate(request, username=user_obj.username, password=password)
            except User.DoesNotExist:
                pass
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid email/username or password.')
    return redirect('landing')


def user_signup(request):
    """Handle user registration"""
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        
        # Validate passwords match
        if password1 != password2:
            messages.error(request, 'Passwords do not match.')
            return redirect('landing')
        
        # Check if username already exists
        from django.contrib.auth.models import User
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return redirect('landing')
        
        # Check if email already exists
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists.')
            return redirect('landing')
        
        # Create the user
        try:
            user = User.objects.create_user(username=username, email=email, password=password1)
            login(request, user)
            messages.success(request, 'Account created successfully! Welcome!')
            return redirect('dashboard')
        except Exception as e:
            messages.error(request, f'Error creating account: {str(e)}')
    return redirect('landing')


def user_logout(request):
    """Handle user logout"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('landing')


@login_required
def dashboard(request):
    """Dashboard with statistics"""
    total_students = Student.objects.count()
    total_courses = Course.objects.count()
    recent_students = Student.objects.all()[:5]
    
    # Get notifications for current user
    notifications = Notification.objects.filter(user=request.user)[:10]
    unread_count = Notification.objects.filter(user=request.user, is_read=False).count()
    
    context = {
        'total_students': total_students,
        'total_courses': total_courses,
        'recent_students': recent_students,
        'notifications': notifications,
        'unread_count': unread_count,
    }
    return render(request, 'dashboard.html', context)


@login_required
def student_list(request):
    """Display all students with search functionality"""
    search_query = request.GET.get('search', '')
    
    if search_query:
        students = Student.objects.filter(
            Q(full_name__icontains=search_query) |
            Q(email__icontains=search_query) |
            Q(course__name__icontains=search_query)
        )
    else:
        students = Student.objects.all()
    
    context = {
        'students': students,
        'search_query': search_query,
    }
    return render(request, 'students.html', context)


@login_required
def student_add(request):
    """Add a new student"""
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save()
            messages.success(request, 'Student added successfully!')
            
            # Create notification for all users
            for user in User.objects.all():
                Notification.objects.create(
                    user=user,
                    notification_type='student_added',
                    title='New student added',
                    message=f'{student.full_name} joined {student.course.name if student.course else "the system"}'
                )
            
            return redirect('student_list')
        else:
            for error in form.errors.values():
                messages.error(request, error)
    else:
        form = StudentForm()
    
    context = {'form': form}
    return render(request, 'add-student.html', context)


@login_required
def student_edit(request, student_id):
    """Edit an existing student"""
    student = get_object_or_404(Student, id=student_id)
    
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            updated_student = form.save()
            messages.success(request, 'Student updated successfully!')
            
            # Create notification for all users
            for user in User.objects.all():
                Notification.objects.create(
                    user=user,
                    notification_type='student_updated',
                    title='Student information updated',
                    message=f'{updated_student.full_name} profile was modified'
                )
            
            return redirect('student_list')
        else:
            for error in form.errors.values():
                messages.error(request, error)
    else:
        form = StudentForm(instance=student)
    
    context = {
        'form': form,
        'student': student,
    }
    return render(request, 'edit-student.html', context)


@login_required
def student_delete(request, student_id):
    """Delete a student"""
    student = get_object_or_404(Student, id=student_id)
    
    if request.method == 'POST':
        student_name = student.full_name
        student.delete()
        messages.success(request, f'Student {student_name} deleted successfully!')
        
        # Create notification for all users
        for user in User.objects.all():
            Notification.objects.create(
                user=user,
                notification_type='student_deleted',
                title='Student removed',
                message=f'{student_name} was removed from the system'
            )
        
        return redirect('student_list')
    
    return redirect('student_list')


@login_required
def course_list(request):
    """Display all courses"""
    search_query = request.GET.get('search', '')
    
    if search_query:
        courses = Course.objects.filter(name__icontains=search_query)
    else:
        courses = Course.objects.all()
    
    context = {
        'courses': courses,
        'search_query': search_query,
    }
    return render(request, 'courses.html', context)


@login_required
def course_add(request):
    """Add a new course"""
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            course = form.save()
            messages.success(request, 'Course added successfully!')
            
            # Create notification for all users
            for user in User.objects.all():
                Notification.objects.create(
                    user=user,
                    notification_type='course_added',
                    title='New course added',
                    message=f'{course.name} course is now available'
                )
            
            return redirect('course_list')
        else:
            for error in form.errors.values():
                messages.error(request, error)
    
    return redirect('course_list')


@login_required
def course_delete(request, course_id):
    """Delete a course"""
    course = get_object_or_404(Course, id=course_id)
    
    if request.method == 'POST':
        course_name = course.name
        course.delete()
        messages.success(request, f'Course {course_name} deleted successfully!')
        
        # Create notification for all users
        for user in User.objects.all():
            Notification.objects.create(
                user=user,
                notification_type='course_deleted',
                title='Course removed',
                message=f'{course_name} course was removed'
            )
    
    return redirect('course_list')


@login_required
def mark_notification_read(request, notification_id):
    """Mark a single notification as read"""
    notification = get_object_or_404(Notification, id=notification_id, user=request.user)
    notification.is_read = True
    notification.save()
    return redirect('dashboard')


@login_required
def mark_all_notifications_read(request):
    """Mark all notifications as read for the current user"""
    Notification.objects.filter(user=request.user, is_read=False).update(is_read=True)
    return redirect('dashboard')
