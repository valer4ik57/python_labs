import sys
from pathlib import Path

from files_lab import read_matrix, selected_sum
from table import column_sums, row_sums


def read_positive_integer():
    while True:
        try:
            number = int(input("Размер: "))
        except ValueError:
            print("Это не целое число")
        else:
            if number > 0:
                return number
            print("Размер должен быть больше нуля")


def main():
    folder = Path(__file__).resolve().parent
    try:
        matrix = read_matrix(folder / "matrix.txt")
        rows = " ".join(str(value) for value in row_sums(matrix))
        columns = " ".join(str(value) for value in column_sums(matrix))
        report = f"Суммы строк: {rows}\nСуммы столбцов: {columns}\n"
        report += f"Результат варианта: {selected_sum(matrix)}\n"
        (folder / "report.txt").write_text(report, encoding="utf-8")
    except FileNotFoundError as error:
        print(f"Файл не найден: {error.filename}")
    except UnicodeError:
        print("Не удалось прочитать файл в UTF-8")
    except ValueError as error:
        print(f"Ошибка формата: {error}")
    except OSError as error:
        print(f"Ошибка доступа: {error}")
    else:
        print("Отчёт сохранён в report.txt")


if __name__ == "__main__":
    if sys.argv[1:] == ["size"]:
        print(f"Принят размер: {read_positive_integer()}")
    else:
        main()
