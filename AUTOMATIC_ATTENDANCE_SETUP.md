# Automatic Attendance System Setup

## Overview
This system automatically marks students as absent if they don't mark their attendance within 24 hours of the previous day.

## Features Implemented

### 1. Face Recognition Attendance
- Students upload face images during registration
- Integrated face recognition in the main attendance marking process
- Live camera capture instead of file upload
- Face verification compares captured image with registered face image
- Only today's date attendance can be marked
- If face doesn't match, shows "Face not match" error
- One-click process: Capture face → Mark attendance

## How It Works:

1. **Student Registration**: Students upload face images during signup
2. **Live Camera Feed**: Students see live camera feed on attendance page
3. **Face Capture**: Click "Capture Face" to take a photo using webcam
4. **Face Verification**: Click "Mark Attendance with Face Verification" to verify
5. **Verification Process**: System compares captured face with registered face image
6. **Attendance Marking**: If faces match, marks as present for today only
7. **Error Handling**: If faces don't match, shows "Face not match" error
8. **Automatic Absent**: Daily script marks absent students who missed attendance within 24 hours

### 2. Automatic Absent Marking
- Management command `mark_absent` marks students absent for previous day
- Only affects active students (status=1)
- Runs daily to check for missing attendance records

### 3. Date Restrictions
- All attendance marking is restricted to today's date only
- Prevents marking attendance for past or future dates

## Setup Instructions

### 1. Daily Absent Marking Setup (Windows)

#### Option A: Windows Task Scheduler
1. Open Windows Task Scheduler
2. Create a new task:
   - Name: "Mark Student Attendance Absent"
   - Trigger: Daily at 11:59 PM (or your preferred time)
   - Action: Start a program
   - Program/script: `C:\path\to\your\project\SIH\mark_absent_daily.bat`
   - Start in: `C:\path\to\your\project\SIH`

#### Option B: Manual Execution
Run the batch file daily:
```batch
cd /d C:\path\to\your\project\SIH
mark_absent_daily.bat
```

### 2. Linux/Mac Setup (Cron Job)
Add to crontab:
```bash
# Run daily at 11:59 PM
59 23 * * * cd /path/to/your/project/SIH && python manage.py mark_absent >> attendance_log.txt 2>&1
```

### 3. Testing the System

#### Test Face Recognition:
1. Register a student with a face image
2. Login as that student
3. Go to userhome page
4. Use "Face Recognition Attendance" section
5. Upload the same face image
6. Should mark attendance as present

#### Test Absent Marking:
1. Create test students
2. Don't mark attendance for a day
3. Run: `python manage.py mark_absent`
4. Check database - students should be marked absent for previous day

## API Endpoints

### Face Recognition Attendance
- **URL**: `/verify-face-attendance/`
- **Method**: POST
- **Data**: `face_image`, `student_id`, `date`, `subject`
- **Response**: JSON with success/error message

### Manual Attendance
- **URL**: `/mark-attendance/`
- **Method**: POST
- **Data**: JSON with `student_id`, `date`, `subject`, `status`
- **Response**: JSON with success/error message

## Error Messages

- **Date Restriction**: "Attendance can only be marked for today's date"
- **Face Mismatch**: "Face not match"
- **Missing Data**: "Date, subject, and face image are required"

## Database Models

### Student
- Stores student information and face image path
- Links to Django User model

### Attendance
- Records daily attendance with status (present/absent)
- Links to Student and User (marked_by)

### AttendanceReport
- Monthly attendance summaries
- Auto-calculated percentages

## Security Features

- CSRF protection on all forms
- User authentication required
- Face image validation
- Date restrictions prevent manipulation

## Maintenance

### Regular Tasks:
1. Run `mark_absent` command daily
2. Monitor attendance_log.txt for execution logs
3. Clean up temp face image files periodically
4. Backup database regularly

### Troubleshooting:
- Check attendance_log.txt for errors
- Verify face images are properly stored
- Ensure proper file permissions
- Check database connections