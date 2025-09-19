from django.db import models

# Create your models here.
# attendance_sayatem/models.py
from django.db import models
from django.contrib.auth.models import User

class Register(models.Model):
    regid = models.AutoField(primary_key=True)
    firstname = models.CharField(max_length=30)
    email = models.CharField(max_length=30, unique=True)
    password = models.CharField(max_length=30)
    phone = models.CharField(max_length=30)
    address = models.CharField(max_length=500)
    face_image = models.ImageField(upload_to='faces/', null=True, blank=True)
    course = models.CharField(max_length=30)
    gender = models.CharField(max_length=30)
    status = models.IntegerField(default=0)
    role = models.CharField(max_length=30)
    info = models.CharField(max_length=30)
    verification_token = models.CharField(max_length=32, null=True, blank=True)
    is_verified = models.BooleanField(default=False)
    
    def __str__(self):
        return self.email

class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    student_id = models.CharField(max_length=20, unique=True)
    class_name = models.CharField(max_length=50)
    date_of_birth = models.DateField(null=True, blank=True)
    address = models.TextField()
    phone_number = models.CharField(max_length=15)
    face_image = models.ImageField(upload_to='faces/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name} ({self.student_id})"

class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    date = models.DateField()
    status = models.CharField(max_length=10, choices=[('present', 'Present'), ('absent', 'Absent')])
    subject = models.CharField(max_length=50)
    marked_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ['student', 'date', 'subject']

    def __str__(self):
        return f"{self.student} - {self.date} - {self.status}"

class AttendanceReport(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    month = models.CharField(max_length=7)  # Format: YYYY-MM
    total_days = models.IntegerField()
    present_days = models.IntegerField()
    absent_days = models.IntegerField()
    attendance_percentage = models.FloatField()
    
    class Meta:
        unique_together = ['student', 'month']
    
    def __str__(self):
        return f"{self.student} - {self.month} - {self.attendance_percentage}%"