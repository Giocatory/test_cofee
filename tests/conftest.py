import csv
import tempfile
from pathlib import Path

import pytest


@pytest.fixture
def sample_csv_data() -> str:
    """Пример данных CSV."""
    return """student,date,coffee_spent,sleep_hours,study_hours,mood,exam
Алексей Смирнов,2024-06-01,450,4.5,12,норм,Математика
Алексей Смирнов,2024-06-02,500,4.0,14,устал,Математика
Алексей Смирнов,2024-06-03,550,3.5,16,зомби,Математика
Дарья Петрова,2024-06-01,200,7.0,6,отл,Математика
Дарья Петрова,2024-06-02,250,6.5,8,норм,Математика
Дарья Петрова,2024-06-03,300,6.0,9,норм,Математика
Иван Кузнецов,2024-06-01,600,3.0,15,зомби,Математика
Иван Кузнецов,2024-06-02,650,2.5,17,зомби,Математика
Иван Кузнецов,2024-06-03,700,2.0,18,не выжил,Математика
"""


@pytest.fixture
def temp_csv_file(sample_csv_data: str) -> Path:
    """Временный CSV-файл с тестовыми данными."""
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".csv", delete=False, encoding="utf-8"
    ) as f:
        f.write(sample_csv_data)
        return Path(f.name)


@pytest.fixture
def temp_csv_files(sample_csv_data: str) -> list[Path]:
    """Несколько временных CSV-файлов."""
    files = []
    for i in range(2):
        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".csv", delete=False, encoding="utf-8"
        ) as f:
            f.write(sample_csv_data)
            files.append(Path(f.name))
    return files


@pytest.fixture
def registry_with_reports():
    """Реестр с зарегистрированными отчётами."""
    from reports.base import ReportRegistry
    from reports.median_coffee import MedianCoffeeReport

    registry = ReportRegistry()
    registry.register(MedianCoffeeReport())
    return registry