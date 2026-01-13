from django.db import models
from django.contrib.auth.models import User

class Course(models.Model):
    """Course model - Represents academic courses"""
    name = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    def student_count(self):
        return self.student_set.count()


class Student(models.Model):
    """Student model - Represents students in the system"""
    full_name = models.CharField(max_length=200)
    email = models.EmailField(unique=True)
    age = models.IntegerField()
    course = models.ForeignKey(Course, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return self.full_name


class Notification(models.Model):
    """Notification model - Represents system notifications"""
    NOTIFICATION_TYPES = [
        ('student_added', 'Student Added'),
        ('student_updated', 'Student Updated'),
        ('student_deleted', 'Student Deleted'),
        ('course_added', 'Course Added'),
        ('course_updated', 'Course Updated'),
        ('course_deleted', 'Course Deleted'),
        ('system', 'System Notification'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    notification_type = models.CharField(max_length=20, choices=NOTIFICATION_TYPES)
    title = models.CharField(max_length=200)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.title} - {self.user.username}"
    
    def get_icon_class(self):
        """Return Bootstrap icon class based on notification type"""
        icons = {
            'student_added': 'bi-person-plus-fill',
            'student_updated': 'bi-pencil-square',
            'student_deleted': 'bi-person-dash-fill',
            'course_added': 'bi-book-fill',
            'course_updated': 'bi-book-half',
            'course_deleted': 'bi-trash-fill',
            'system': 'bi-check-circle-fill',
        }
        return icons.get(self.notification_type, 'bi-bell-fill')
    
    def get_icon_color(self):
        """Return color based on notification type"""
        colors = {
            'student_added': 'var(--neon-blue)',
            'student_updated': 'var(--warning)',
            'student_deleted': 'var(--danger)',
            'course_added': 'var(--success)',
            'course_updated': 'var(--warning)',
            'course_deleted': 'var(--danger)',
            'system': 'var(--purple)',
        }
        return colors.get(self.notification_type, 'var(--neon-blue)')
    
    def get_background_color(self):
        """Return background color based on notification type"""
        backgrounds = {
            'student_added': 'rgba(59, 130, 246, 0.2)',
            'student_updated': 'rgba(249, 115, 22, 0.2)',
            'student_deleted': 'rgba(239, 68, 68, 0.2)',
            'course_added': 'rgba(16, 185, 129, 0.2)',
            'course_updated': 'rgba(249, 115, 22, 0.2)',
            'course_deleted': 'rgba(239, 68, 68, 0.2)',
            'system': 'rgba(168, 85, 247, 0.2)',
        }
        return backgrounds.get(self.notification_type, 'rgba(59, 130, 246, 0.2)')
