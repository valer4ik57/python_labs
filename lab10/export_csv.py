import csv
from pathlib import Path

from files_lab import read_matrix


def main():
    folder = Path(__file__).resolve().parent
    try:
        matrix = read_matrix(folder / "matrix.txt")
        with (folder / "matrix.csv").open("w", encoding="utf-8", newline="") as file:
            csv.writer(file).writerows(matrix)
    except (ValueError, OSError) as error:
        print(f"Не удалось экспортировать таблицу: {error}")
    else:
        print("Таблица сохранена в matrix.csv")


if __name__ == "__main__":
    main()
