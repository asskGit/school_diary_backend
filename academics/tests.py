from datetime import date
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from users.models import User
from .models import Subject, Grade, Homework


class AcademicsApiTests(APITestCase):
    def setUp(self):
        self.admin = User.objects.create_user(username='admin', email='admin@test.com', password='AdminPass123', role='admin', is_staff=True)
        self.teacher = User.objects.create_user(username='teacher', email='teacher@test.com', password='TeacherPass123', role='teacher')
        self.student = User.objects.create_user(username='student', email='student@test.com', password='StudentPass123', role='student')
        self.subject = Subject.objects.create(name='Math', teacher=self.teacher)
        self.grade = Grade.objects.create(student=self.student, subject=self.subject, value=5, comment='Excellent')

    def auth(self, username, password):
        response = self.client.post(reverse('login'), {'username': username, 'password': password}, format='json')
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {response.data['access']}")

    def test_student_can_view_only_own_grades(self):
        self.auth('student', 'StudentPass123')
        response = self.client.get('/api/grades/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_teacher_can_create_grade(self):
        self.auth('teacher', 'TeacherPass123')
        response = self.client.post(
            '/api/grades/',
            {'student': self.student.id, 'subject': self.subject.id, 'value': 4, 'comment': 'Good'},
            format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_student_cannot_create_grade(self):
        self.auth('student', 'StudentPass123')
        response = self.client.post(
            '/api/grades/',
            {'student': self.student.id, 'subject': self.subject.id, 'value': 4, 'comment': 'Good'},
            format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_teacher_can_create_homework(self):
        self.auth('teacher', 'TeacherPass123')
        response = self.client.post(
            '/api/homework/',
            {'subject': self.subject.id, 'description': 'Solve exercises 1-5', 'due_date': str(date.today())},
            format='json'
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Homework.objects.count(), 1)
