from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import datetime, timedelta
from attendance_system.models import Student, Attendance, Register
from attendance_system.views import _update_monthly_report


class Command(BaseCommand):
    help = 'Mark absent students who haven\'t marked attendance within 24 hours'

    def handle(self, *args, **options):
        today = timezone.now().date()
        yesterday = today - timedelta(days=1)

        # Get all active students
        active_students = Student.objects.filter(
            user__register__status=1,
            user__register__role='user'
        )

        absent_count = 0

        for student in active_students:
            # Check if student has attendance record for yesterday
            has_attendance = Attendance.objects.filter(
                student=student,
                date=yesterday
            ).exists()

            if not has_attendance:
                # Mark as absent for yesterday
                attendance, created = Attendance.objects.get_or_create(
                    student=student,
                    date=yesterday,
                    defaults={
                        'status': 'absent',
                        'subject': 'Auto-marked'
                    }
                )

                if created:
                    # Update monthly report
                    _update_monthly_report(student, yesterday)
                    absent_count += 1
                    self.stdout.write(
                        self.style.SUCCESS(
                            f'Marked absent: {student.user.get_full_name()} for {yesterday}'
                        )
                    )

        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully marked {absent_count} students as absent for {yesterday}'
            )
        )