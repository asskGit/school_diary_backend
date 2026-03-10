from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Grade, Homework
from .permissions import IsTeacherOrAdminForWrite, IsTeacherOrAdminCreateOnly
from .serializers import GradeSerializer, HomeworkSerializer


class GradeListCreateView(generics.ListCreateAPIView):
    serializer_class = GradeSerializer
    permission_classes = [IsTeacherOrAdminForWrite]

    def get_queryset(self):
        user = self.request.user
        queryset = Grade.objects.select_related('student', 'subject', 'subject__teacher').all()

        if user.role == 'admin':
            return queryset
        if user.role == 'teacher':
            return queryset.filter(subject__teacher=user)
        if user.role == 'student':
            return queryset.filter(student=user)
        return queryset.none()


class GradeUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = GradeSerializer
    permission_classes = [IsTeacherOrAdminForWrite]

    def get_queryset(self):
        user = self.request.user
        queryset = Grade.objects.select_related('student', 'subject', 'subject__teacher').all()

        if user.role == 'admin':
            return queryset
        if user.role == 'teacher':
            return queryset.filter(subject__teacher=user)
        return queryset.none()


class HomeworkListCreateView(generics.ListCreateAPIView):
    serializer_class = HomeworkSerializer
    permission_classes = [IsTeacherOrAdminCreateOnly]

    def get_queryset(self):
        return Homework.objects.select_related('subject', 'created_by').all().order_by('due_date')

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)
