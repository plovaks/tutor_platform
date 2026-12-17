from rest_framework import serializers

from .models import Task, Topic


class TopicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Topic
        fields = ("id", "parent", "title", "ege_task_number", "position")
        read_only_fields = fields


class TaskForTeacherSerializer(serializers.ModelSerializer):

    topic_title = serializers.CharField(source="topic.title", read_only=True)

    class Meta:
        model = Task
        fields = (
            "id",
            "topic",
            "topic_title",
            "ege_task_number",
            "condition",
            "answer_type",
            "correct_answer",
            "solution",
            "difficulty",
        )
        read_only_fields = fields