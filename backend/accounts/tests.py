from django.urls import reverse
from rest_framework.test import APITestCase

from .models import User


class AuthTests(APITestCase):
    def register(self, **overrides):
        data = {
            "email": "polina@example.com",
            "name": "Полина",
            "role": "teacher",
            "password": "str0ng-pass-123",
        }
        data.update(overrides)
        return self.client.post(reverse("register"), data, format="json")

    def test_register_returns_tokens_and_user(self):
        resp = self.register()
        self.assertEqual(resp.status_code, 201)
        self.assertIn("access", resp.data)
        self.assertIn("refresh", resp.data)
        self.assertEqual(resp.data["user"]["role"], "teacher")
        self.assertNotIn("password", resp.data["user"])

    def test_cannot_register_duplicate_email(self):
        self.register()
        resp = self.register(email="POLINA@example.com")
        self.assertEqual(resp.status_code, 400)

    def test_cannot_register_with_invalid_role(self):
        resp = self.register(role="admin")
        self.assertEqual(resp.status_code, 400)

    def test_weak_password_rejected(self):
        resp = self.register(password="12345678")
        self.assertEqual(resp.status_code, 400)

    def test_login_and_me(self):
        self.register(role="student")
        resp = self.client.post(
            reverse("login"),
            {"email": "polina@example.com", "password": "str0ng-pass-123"},
            format="json",
        )
        self.assertEqual(resp.status_code, 200)

        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {resp.data['access']}")
        me = self.client.get(reverse("me"))
        self.assertEqual(me.status_code, 200)
        self.assertEqual(me.data["email"], "polina@example.com")
        self.assertEqual(me.data["role"], "student")

    def test_me_requires_auth(self):
        resp = self.client.get(reverse("me"))
        self.assertEqual(resp.status_code, 401)

    def test_wrong_password(self):
        self.register()
        resp = self.client.post(
            reverse("login"),
            {"email": "polina@example.com", "password": "nope"},
            format="json",
        )
        self.assertEqual(resp.status_code, 401)

    def test_role_helpers(self):
        teacher = User.objects.create_user("t@example.com", "pass12345!", name="T", role="teacher")
        student = User.objects.create_user("s@example.com", "pass12345!", name="S", role="student")
        self.assertTrue(teacher.is_teacher and not teacher.is_student)
        self.assertTrue(student.is_student and not student.is_teacher)