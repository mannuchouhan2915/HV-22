@echo off
REM Daily script to mark absent students
REM Run this script daily at a specific time using Windows Task Scheduler

cd /d %~dp0
python manage.py mark_absent
echo Attendance check completed at %date% %time% >> attendance_log.txt