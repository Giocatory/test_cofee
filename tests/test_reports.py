import pytest
from pathlib import Path

from reports.base import ReportRegistry, StudentRecord
from reports.median_coffee import MedianCoffeeReport


class TestStudentRecord:
    """Тесты для модели StudentRecord."""

    def test_create_record(self):
        """Создание записи о студенте."""
        record = StudentRecord(
            student="Иван",
            date="2024-06-01",
            coffee_spent=500,
            sleep_hours=5.5,
            study_hours=10,
            mood="норм",
            exam="Математика",
        )
        assert record.student == "Иван"
        assert record.coffee_spent == 500
        assert record.sleep_hours == 5.5


class TestMedianCoffeeReport:
    """Тесты для отчёта median-coffee."""

    def test_report_name(self):
        """Проверка имени отчёта."""
        report = MedianCoffeeReport()
        assert report.name == "median-coffee"

    def test_report_columns(self):
        """Проверка колонок отчёта."""
        report = MedianCoffeeReport()
        assert report.columns == ["student", "median_coffee"]

    def test_generate_single_student(self):
        """Генерация отчёта для одного студента."""
        report = MedianCoffeeReport()
        records = [
            StudentRecord("Алексей", "2024-06-01", 400, 5.0, 10, "норм", "Математика"),
            StudentRecord("Алексей", "2024-06-02", 500, 4.5, 12, "устал", "Математика"),
            StudentRecord("Алексей", "2024-06-03", 600, 4.0, 14, "зомби", "Математика"),
        ]
        result = report.generate(records)
        assert len(result) == 1
        assert result[0]["student"] == "Алексей"
        assert result[0]["median_coffee"] == 500  # медиана из [400, 500, 600]

    def test_generate_multiple_students(self):
        """Генерация отчёта для нескольких студентов."""
        report = MedianCoffeeReport()
        records = [
            StudentRecord("Алексей", "2024-06-01", 500, 5.0, 10, "норм", "Математика"),
            StudentRecord("Дарья", "2024-06-01", 200, 7.0, 6, "отл", "Математика"),
            StudentRecord("Иван", "2024-06-01", 700, 3.0, 15, "зомби", "Математика"),
        ]
        result = report.generate(records)
        assert len(result) == 3
        # Проверка сортировки по убыванию
        assert result[0]["median_coffee"] >= result[1]["median_coffee"]
        assert result[1]["median_coffee"] >= result[2]["median_coffee"]

    def test_generate_sorted_descending(self):
        """Проверка сортировки по убыванию трат."""
        report = MedianCoffeeReport()
        records = [
            StudentRecord("Студент1", "2024-06-01", 100, 5.0, 10, "норм", "Математика"),
            StudentRecord("Студент2", "2024-06-01", 300, 5.0, 10, "норм", "Математика"),
            StudentRecord("Студент3", "2024-06-01", 200, 5.0, 10, "норм", "Математика"),
        ]
        result = report.generate(records)
        assert result[0]["student"] == "Студент2"
        assert result[1]["student"] == "Студент3"
        assert result[2]["student"] == "Студент1"

    def test_generate_even_count_median(self):
        """Проверка медианы для чётного количества значений."""
        report = MedianCoffeeReport()
        records = [
            StudentRecord("Алексей", "2024-06-01", 400, 5.0, 10, "норм", "Математика"),
            StudentRecord("Алексей", "2024-06-02", 500, 4.5, 12, "устал", "Математика"),
        ]
        result = report.generate(records)
        assert result[0]["median_coffee"] == 450  # медиана из [400, 500]


class TestReportRegistry:
    """Тесты для реестра отчётов."""

    def test_register_report(self, registry_with_reports):
        """Регистрация отчёта."""
        assert "median-coffee" in registry_with_reports.list_reports()

    def test_get_existing_report(self, registry_with_reports):
        """Получение существующего отчёта."""
        report = registry_with_reports.get("median-coffee")
        assert isinstance(report, MedianCoffeeReport)

    def test_get_nonexistent_report(self, registry_with_reports):
        """Получение несуществующего отчёта."""
        with pytest.raises(ValueError, match="не найден"):
            registry_with_reports.get("nonexistent-report")

    def test_list_reports(self, registry_with_reports):
        """Список всех отчётов."""
        reports = registry_with_reports.list_reports()
        assert "median-coffee" in reports


class TestMain:
    """Тесты для основного скрипта."""

    def test_read_csv_files(self, temp_csv_file):
        """Чтение CSV-файлов."""
        from main import read_csv_files

        records = read_csv_files([str(temp_csv_file)])
        assert len(records) == 9
        assert records[0].student == "Алексей Смирнов"

    def test_read_multiple_csv_files(self, temp_csv_files):
        """Чтение нескольких CSV-файлов."""
        from main import read_csv_files

        records = read_csv_files([str(f) for f in temp_csv_files])
        assert len(records) == 18  # 9 записей × 2 файла

    def test_read_nonexistent_file(self):
        """Чтение несуществующего файла."""
        from main import read_csv_files

        with pytest.raises(FileNotFoundError):
            read_csv_files(["nonexistent.csv"])

    def test_display_report_empty(self, capsys):
        """Вывод пустого отчёта."""
        from main import display_report

        display_report([], ["student", "median_coffee"])
        captured = capsys.readouterr()
        assert "Нет данных" in captured.out

    def test_display_report_with_data(self, capsys):
        """Вывод отчёта с данными."""
        from main import display_report

        data = [
            {"student": "Иван", "median_coffee": 500},
            {"student": "Дарья", "median_coffee": 300},
        ]
        display_report(data, ["student", "median_coffee"])
        captured = capsys.readouterr()
        assert "Иван" in captured.out
        assert "Дарья" in captured.out
        assert "500" in captured.out


class TestIntegration:
    """Интеграционные тесты."""

    def test_full_pipeline(self, temp_csv_file, capsys):
        """Полный пайплайн: чтение → генерация → вывод."""
        from main import read_csv_files, display_report
        from reports.median_coffee import MedianCoffeeReport

        records = read_csv_files([str(temp_csv_file)])
        report = MedianCoffeeReport()
        data = report.generate(records)
        display_report(data, report.columns)

        captured = capsys.readouterr()
        assert "Алексей Смирнов" in captured.out
        assert "Иван Кузнецов" in captured.out
        assert "Дарья Петрова" in captured.out