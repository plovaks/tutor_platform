from django.core.management.base import BaseCommand

from content.models import Task, Topic

DEMO = {
    "Логарифмы": [
        (r"Найдите значение выражения $\log_2 32 + \log_3 9$.", "7",
         r"$\log_2 32 = 5$, $\log_3 9 = 2$, сумма равна 7.", 1),
        (r"Найдите значение выражения $\log_5 75 - \log_5 3$.", "2",
         r"$\log_5 75 - \log_5 3 = \log_5 25 = 2$.", 1),
        (r"Найдите значение выражения $\log_6 4 + \log_6 9$.", "2",
         r"$\log_6 (4 \cdot 9) = \log_6 36 = 2$.", 1),
        (r"Найдите значение выражения $7^{\log_7 5 + 1}$.", "35",
         r"$7^{\log_7 5} \cdot 7 = 5 \cdot 7 = 35$.", 2),
        (r"Решите уравнение $\log_2 (x + 3) = 4$.", "13",
         r"$x + 3 = 2^4 = 16$, отсюда $x = 13$.", 1),
        (r"Решите уравнение $\log_3 (2x - 1) = 2$.", "5",
         r"$2x - 1 = 3^2 = 9$, отсюда $x = 5$.", 2),
    ],
    "Производная": [
        (r"Найдите значение производной функции $f(x) = x^3 - 2x$ в точке $x_0 = 2$.", "10",
         r"$f'(x) = 3x^2 - 2$, $f'(2) = 12 - 2 = 10$.", 1),
        (r"Найдите значение производной функции $f(x) = x^4 - 3x^2$ в точке $x_0 = 1$.", "-2",
         r"$f'(x) = 4x^3 - 6x$, $f'(1) = 4 - 6 = -2$.", 1),
        (r"Прямая $y = 4x + 7$ параллельна касательной к графику функции "
         r"$y = x^2 + 6x + 9$. Найдите абсциссу точки касания.", "-1",
         r"Угловой коэффициент касательной равен 4: $y' = 2x + 6 = 4$, отсюда $x = -1$.", 2),
        (r"Материальная точка движется прямолинейно по закону $x(t) = 2t^2 - 3t + 1$ "
         r"($x$ — в метрах, $t$ — в секундах). Найдите её скорость (в м/с) в момент времени $t = 4$ с.", "13",
         r"$v(t) = x'(t) = 4t - 3$, $v(4) = 13$.", 2),
        (r"Найдите точку максимума функции $y = x^3 - 12x + 5$.", "-2",
         r"$y' = 3x^2 - 12 = 0$ при $x = \pm 2$. Производная меняет знак с «+» на «−» "
         r"в точке $x = -2$, это точка максимума.", 3),
        (r"Найдите наименьшее значение функции $y = x^2 - 6x + 1$ на отрезке $[0; 5]$.", "-8",
         r"Вершина параболы $x = 3$ лежит на отрезке, $y(3) = 9 - 18 + 1 = -8$.", 2),
        (r"Найдите наибольшее значение функции $y = x^3 - 3x$ на отрезке $[-2; 0]$.", "2",
         r"$y' = 3x^2 - 3 = 0$ при $x = -1$ (на отрезке). $y(-2) = -2$, $y(-1) = 2$, "
         r"$y(0) = 0$. Наибольшее значение равно 2.", 3),
    ],
}


class Command(BaseCommand):
    help = "Наполняет базу демо-темами и задачами"

    def handle(self, *args, **options):
        root, _ = Topic.objects.get_or_create(
            title="Алгебра", parent=None, defaults={"position": 1}
        )
        created = 0
        for position, (title, tasks) in enumerate(DEMO.items(), start=1):
            topic, _ = Topic.objects.get_or_create(
                title=title, parent=root, defaults={"position": position}
            )
            for condition, answer, solution, difficulty in tasks:
                _, was_created = Task.objects.get_or_create(
                    topic=topic,
                    condition=condition,
                    defaults={
                        "answer_type": Task.AnswerType.SHORT,
                        "correct_answer": answer,
                        "solution": solution,
                        "difficulty": difficulty,
                        "source": "демо",
                    },
                )
                created += was_created
        self.stdout.write(self.style.SUCCESS(f"Готово. Новых задач: {created}"))