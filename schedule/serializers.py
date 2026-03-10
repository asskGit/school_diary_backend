from rest_framework import serializers
from .models import Schedule


class ScheduleSerializer(serializers.ModelSerializer):
    class_name = serializers.CharField(source='school_class.name', read_only=True)
    subject_name = serializers.CharField(source='subject.name', read_only=True)

    class Meta:
        model = Schedule
        fields = ('id', 'school_class', 'class_name', 'subject', 'subject_name', 'weekday', 'lesson_number', 'start_time', 'end_time')
