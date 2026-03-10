from rest_framework import serializers
from .models import Subject, Grade, Homework


class SubjectSerializer(serializers.ModelSerializer):
    teacher_name = serializers.CharField(source='teacher.username', read_only=True)

    class Meta:
        model = Subject
        fields = ('id', 'name', 'teacher', 'teacher_name')


class GradeSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(source='student.username', read_only=True)
    subject_name = serializers.CharField(source='subject.name', read_only=True)

    class Meta:
        model = Grade
        fields = ('id', 'student', 'student_name', 'subject', 'subject_name', 'value', 'comment', 'created_at')
        read_only_fields = ('id', 'created_at')

    def validate_value(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError('Grade value must be between 1 and 5.')
        return value


class HomeworkSerializer(serializers.ModelSerializer):
    subject_name = serializers.CharField(source='subject.name', read_only=True)
    created_by_name = serializers.CharField(source='created_by.username', read_only=True)

    class Meta:
        model = Homework
        fields = ('id', 'subject', 'subject_name', 'description', 'due_date', 'created_by', 'created_by_name', 'created_at')
        read_only_fields = ('id', 'created_at', 'created_by')
