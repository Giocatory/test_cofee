from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Any


@dataclass
class StudentRecord:
    """Запись данных о студенте."""

    student: str
    date: str
    coffee_spent: int
    sleep_hours: float
    study_hours: int
    mood: str
    exam: str


class Report(ABC):
    """Базовый класс для всех отчётов."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Уникальное имя отчёта."""
        pass

    @property
    @abstractmethod
    def columns(self) -> list[str]:
        """Названия колонок для вывода."""
        pass

    @abstractmethod
    def generate(self, records: list[StudentRecord]) -> list[dict[str, Any]]:
        """
        Генерация отчёта на основе записей.

        Args:
            records: Список записей о студентах.

        Returns:
            Список словарей с данными отчёта.
        """
        pass


class ReportRegistry:
    """Реестр доступных отчётов."""

    def __init__(self) -> None:
        self._reports: dict[str, Report] = {}

    def register(self, report: Report) -> None:
        """Регистрация отчёта."""
        self._reports[report.name] = report

    def get(self, name: str) -> Report:
        """Получение отчёта по имени."""
        if name not in self._reports:
            available = ", ".join(self._reports.keys())
            raise ValueError(f"Отчёт '{name}' не найден. Доступные: {available}")
        return self._reports[name]

    def list_reports(self) -> list[str]:
        """Список всех зарегистрированных отчётов."""
        return list(self._reports.keys())