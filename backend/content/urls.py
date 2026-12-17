from django.urls import path

from .views import TaskListView, TopicListView

urlpatterns = [
    path("topics/", TopicListView.as_view(), name="topic-list"),
    path("tasks/", TaskListView.as_view(), name="task-list"),
]