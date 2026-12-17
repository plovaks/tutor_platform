from django.urls import reverse
from rest_framework.test import APITestCase

from accounts.models import User

from .models import Task, Topic


class ContentApiTests(APITestCase):
    def setUp(self):
        self.teacher = User.objects.create_user(
            "t@example.com", "pass12345!", name="Анна", role="teacher"
        )
        self.student = User.objects.create_user(
            "s@example.com", "pass12345!", name="Маша", role="student"
        )
        self.algebra = Topic.objects.create(title="Алгебра")
        self.logs = Topic.objects.create(title="Логарифмы", parent=self.algebra)
        self.deriv = Topic.objects.create(title="Производная", parent=self.algebra)
        Task.objects.create(topic=self.logs, condition="задача 1", correct_answer="7")
        Task.objects.create(topic=self.deriv, condition="задача 2", correct_answer="10")

    def test_topics_require_auth(self):
        resp = self.client.get(reverse("topic-list"))
        self.assertEqual(resp.status_code, 401)

    def test_student_can_see_topics(self):
        self.client.force_authenticate(self.student)
        resp = self.client.get(reverse("topic-list"))
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(len(resp.data), 3)

    def test_teacher_sees_tasks_with_answers(self):
        self.client.force_authenticate(self.teacher)
        resp = self.client.get(reverse("task-list"))
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(len(resp.data), 2)
        self.assertIn("correct_answer", resp.data[0])

    def test_student_cannot_see_tasks(self):
        self.client.force_authenticate(self.student)
        resp = self.client.get(reverse("task-list"))
        self.assertEqual(resp.status_code, 403)

    def test_filter_by_topic(self):
        self.client.force_authenticate(self.teacher)
        resp = self.client.get(reverse("task-list"), {"topic": self.logs.id})
        self.assertEqual(len(resp.data), 1)
        self.assertEqual(resp.data[0]["condition"], "задача 1")

    def test_filter_by_parent_topic_includes_children(self):
        self.client.force_authenticate(self.teacher)
        resp = self.client.get(reverse("task-list"), {"topic": self.algebra.id})
        self.assertEqual(len(resp.data), 2)

    def test_bad_topic_param_is_ignored(self):
        self.client.force_authenticate(self.teacher)
        resp = self.client.get(reverse("task-list"), {"topic": "abc"})
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(len(resp.data), 2)