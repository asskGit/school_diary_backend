from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from users.models import User


class UserModelTests(APITestCase):
    def test_create_user_password_is_hashed(self):
        user = User.objects.create_user(
            username='student1',
            email='student1@example.com',
            password='StrongPass123',
            role='student',
        )
        self.assertNotEqual(user.password, 'StrongPass123')
        self.assertTrue(user.check_password('StrongPass123'))


class AuthApiTests(APITestCase):
    def setUp(self):
        self.admin = User.objects.create_user(
            username='admin1',
            email='admin@example.com',
            password='AdminPass123',
            role='admin',
            is_staff=True,
        )
        self.student = User.objects.create_user(
            username='student1',
            email='student@example.com',
            password='StudentPass123',
            role='student',
        )

    def test_login(self):
        url = reverse('login')
        response = self.client.post(url, {'username': 'student1', 'password': 'StudentPass123'}, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)

    def test_only_admin_can_register_user(self):
        login_response = self.client.post(reverse('login'), {'username': 'student1', 'password': 'StudentPass123'}, format='json')
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {login_response.data['access']}")
        response = self.client.post(
            reverse('register'),
            {
                'username': 'newuser',
                'email': 'newuser@example.com',
                'password': 'NewUserPass123',
                'first_name': 'New',
                'last_name': 'User',
                'role': 'teacher',
            },
            format='json',
        )
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_admin_can_register_user(self):
        login_response = self.client.post(reverse('login'), {'username': 'admin1', 'password': 'AdminPass123'}, format='json')
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {login_response.data['access']}")
        response = self.client.post(
            reverse('register'),
            {
                'username': 'teacher1',
                'email': 'teacher1@example.com',
                'password': 'TeacherPass123',
                'first_name': 'Aida',
                'last_name': 'Teacher',
                'role': 'teacher',
            },
            format='json',
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(User.objects.filter(username='teacher1').count(), 1)
