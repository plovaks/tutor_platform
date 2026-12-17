from django.db import models


class Topic(models.Model):

    parent = models.ForeignKey(
        "self",
        null=True,
        blank=True,
        on_delete=models.CASCADE,
        related_name="children",
    )
    title = models.CharField("название", max_length=200)
    ege_task_number = models.PositiveSmallIntegerField(
        "номер задания ЕГЭ", null=True, blank=True
    )
    position = models.PositiveIntegerField("порядок", default=0)

    class Meta:
        ordering = ["position", "id"]

    def __str__(self):
        return self.title


class Task(models.Model):

    class AnswerType(models.TextChoices):
        SHORT = "short", "Краткий ответ"
        DETAILED = "detailed", "Развёрнутое решение"

    topic = models.ForeignKey(Topic, on_delete=models.CASCADE, related_name="tasks")
    ege_task_number = models.PositiveSmallIntegerField(
        "номер задания ЕГЭ", null=True, blank=True
    )
    condition = models.TextField("условие")
    answer_type = models.CharField(
        "тип ответа", max_length=10, choices=AnswerType.choices, default=AnswerType.SHORT
    )
    correct_answer = models.CharField("правильный ответ", max_length=100, blank=True)
    solution = models.TextField("эталонное решение", blank=True)
    difficulty = models.PositiveSmallIntegerField(
        "сложность (1-3)", default=1, choices=[(1, "лёгкая"), (2, "средняя"), (3, "сложная")]
    )
    source = models.CharField("источник", max_length=200, blank=True)

    def __str__(self):
        return f"#{self.pk} {self.condition[:50]}"