from django.db.models import Q
from rest_framework import generics

from accounts.permissions import IsTeacher

from .models import Task, Topic
from .serializers import TaskForTeacherSerializer, TopicSerializer


class TopicListView(generics.ListAPIView):
    """GET /api/topics/ все темы"""

    queryset = Topic.objects.all()
    serializer_class = TopicSerializer


class TaskListView(generics.ListAPIView):
    """GET /api/tasks/?topic=<id> банк задач для конструктора ДЗ"""

    serializer_class = TaskForTeacherSerializer
    permission_classes = [IsTeacher]

    def get_queryset(self):
        queryset = Task.objects.select_related("topic")

        topic_id = self.request.query_params.get("topic")
        if topic_id and topic_id.isdigit():
            queryset = queryset.filter(
                Q(topic_id=topic_id) | Q(topic__parent_id=topic_id)
            )
        return queryset.order_by("topic__position", "difficulty", "id")