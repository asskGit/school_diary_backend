from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from users.models import User
from .models import Notification


class NotificationApiTests(APITestCase):
    def setUp(self):
        self.student = User.objects.create_user(username='student', email='student@test.com', password='StudentPass123', role='student')
        self.other = User.objects.create_user(username='other', email='other@test.com', password='OtherPass123', role='student')
        self.notification = Notification.objects.create(user=self.student, title='New Grade', message='You have a new grade.')
        self.other_notification = Notification.objects.create(user=self.other, title='Other', message='Other notification.')

    def auth(self):
        response = self.client.post(reverse('login'), {'username': 'student', 'password': 'StudentPass123'}, format='json')
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {response.data['access']}")

    def test_user_sees_only_own_notifications(self):
        self.auth()
        response = self.client.get('/api/notifications/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_user_can_mark_own_notification_as_read(self):
        self.auth()
        response = self.client.patch(f'/api/notifications/{self.notification.id}/read/', {}, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.notification.refresh_from_db()
        self.assertTrue(self.notification.is_read)
