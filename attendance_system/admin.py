# Register our models here by menual.
# attendance_system/admin.py
from django.contrib import admin
from .models import Register, Student,Attendance,AttendanceReport

admin.site.register(Register)
admin.site.register(Student)
admin.site.register(Attendance)
admin.site.register(AttendanceReport)