from collections import defaultdict
from statistics import median

from reports.base import Report, StudentRecord


class MedianCoffeeReport(Report):
    """Отчёт о медианных тратах на кофе по студентам."""

    @property
    def name(self) -> str:
        return "median-coffee"

    @property
    def columns(self) -> list[str]:
        return ["student", "median_coffee"]

    def generate(self, records: list[StudentRecord]) -> list[dict]:
        """
        Генерация отчёта о медианных тратах на кофе.

        Группирует траты по студентам и вычисляет медиану.
        Сортирует по убыванию медианных трат.
        """
        coffee_by_student: defaultdict[str, list[int]] = defaultdict(list)

        for record in records:
            coffee_by_student[record.student].append(record.coffee_spent)

        results = []
        for student, coffee_amounts in coffee_by_student.items():
            median_value = int(median(coffee_amounts))
            results.append({"student": student, "median_coffee": median_value})

        # Сортировка по убыванию трат
        results.sort(key=lambda x: x["median_coffee"], reverse=True)

        return results