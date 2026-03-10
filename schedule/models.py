from django.db import models
from academics.models import SchoolClass, Subject


class Schedule(models.Model):
    WEEKDAY_CHOICES = (
        (1, 'Monday'),
        (2, 'Tuesday'),
        (3, 'Wednesday'),
        (4, 'Thursday'),
        (5, 'Friday'),
        (6, 'Saturday'),
        (7, 'Sunday'),
    )

    school_class = models.ForeignKey(SchoolClass, on_delete=models.CASCADE, related_name='schedules')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='schedules')
    weekday = models.IntegerField(choices=WEEKDAY_CHOICES)
    lesson_number = models.PositiveIntegerField()
    start_time = models.TimeField()
    end_time = models.TimeField()

    class Meta:
        ordering = ['weekday', 'lesson_number']
        unique_together = ('school_class', 'weekday', 'lesson_number')

    def __str__(self):
        return f'{self.school_class.name} - {self.subject.name} - {self.weekday}'
