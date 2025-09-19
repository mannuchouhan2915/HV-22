# attendance_sayatem/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup, name='signup'),
    # path('login/', views.login, name='login'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.custom_logout, name='logout'),
    path('cpassword/', views.cpassword, name='cpassword'),
    path('dashboard/data/', views.DashboardData.as_view(), name='dashboard_data'),
    path('mark-attendance/', views.mark_attendance, name='mark_attendance'),
    path('export-attendance/', views.export_attendance, name='export_attendance'),
    path('userhome/', views.userhome, name='userhome'),
    path('verify-face-attendance/', views.verify_face_attendance, name='verify_face_attendance'),
    path('recognize-face-attendance/', views.recognize_face_attendance, name='recognize_face_attendance'),
    path('myadmin/', views.admin, name='myadmin'),
    path('manageusers/', views.manageusers, name='manageusers'),
    path('manageuserstatus/', views.manageuserstatus, name='manageuserstatus'),
    path('verify', views.verify_account, name='verify_account'),
    # Admin APIs (avoid conflict with Django admin site at /admin/)
    path('api/admin/students/', views.AdminStudentsApi.as_view(), name='admin_students_api'),
    path('api/admin/students/<int:student_id>/', views.AdminStudentDetailApi.as_view(), name='admin_student_detail_api'),
    path('api/admin/attendance/', views.AdminAttendanceApi.as_view(), name='admin_attendance_api'),
    # urls for certification 
    path('certificate/<int:student_id>/', views.generate_certificate, name='generate_certificate'),
    path('certification/', views.certification, name='certification'),
]