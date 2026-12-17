from django.contrib import admin

from .models import Task, Topic


@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    list_display = ("title", "parent", "ege_task_number", "position")
    list_filter = ("parent",)
    search_fields = ("title",)


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("id", "short_condition", "topic", "answer_type", "difficulty")
    list_filter = ("topic", "answer_type", "difficulty")
    search_fields = ("condition",)

    @admin.display(description="Условие")
    def short_condition(self, obj):
        return obj.condition[:70]