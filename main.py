import argparse
import csv
import sys
from pathlib import Path

from tabulate import tabulate

from reports.base import ReportRegistry, StudentRecord
from reports.median_coffee import MedianCoffeeReport


def create_registry() -> ReportRegistry:
    """Создание и регистрация всех доступных отчётов."""
    registry = ReportRegistry()
    registry.register(MedianCoffeeReport())
    return registry


def parse_arguments() -> argparse.Namespace:
    """Парсинг аргументов командной строки."""
    parser = argparse.ArgumentParser(
        description="Генерация отчётов о подготовке студентов к экзаменам",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        help="Пути к CSV-файлам с данными",
    )

    parser.add_argument(
        "--report",
        required=True,
        help="Название отчёта (например: median-coffee)",
    )

    return parser.parse_args()


def read_csv_files(file_paths: list[str]) -> list[StudentRecord]:
    """
    Чтение данных из CSV-файлов.

    Args:
        file_paths: Список путей к файлам.

    Returns:
        Список записей о студентах.

    Raises:
        FileNotFoundError: Если файл не найден.
        ValueError: Если формат файла некорректен.
    """
    records: list[StudentRecord] = []

    for file_path in file_paths:
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"Файл не найден: {file_path}")

        with path.open("r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    record = StudentRecord(
                        student=row["student"],
                        date=row["date"],
                        coffee_spent=int(row["coffee_spent"]),
                        sleep_hours=float(row["sleep_hours"]),
                        study_hours=int(row["study_hours"]),
                        mood=row["mood"],
                        exam=row["exam"],
                    )
                    records.append(record)
                except (KeyError, ValueError) as e:
                    raise ValueError(f"Ошибка в файле {file_path}: {e}") from e

    return records


def display_report(data: list[dict], columns: list[str]) -> None:
    """Вывод отчёта в консоль в виде таблицы."""
    if not data:
        print("Нет данных для отображения")
        return

    table_data = [[row[col] for col in columns] for row in data]
    print(tabulate(table_data, headers=columns, tablefmt="grid"))


def main() -> int:
    """Точка входа приложения."""
    try:
        args = parse_arguments()
        registry = create_registry()

        report = registry.get(args.report)
        records = read_csv_files(args.files)
        data = report.generate(records)

        display_report(data, report.columns)
        return 0

    except FileNotFoundError as e:
        print(f"Ошибка: {e}", file=sys.stderr)
        return 1
    except ValueError as e:
        print(f"Ошибка данных: {e}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Неожиданная ошибка: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())