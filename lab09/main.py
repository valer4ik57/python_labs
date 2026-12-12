from table import column_sums, diagonal_pattern, row_sums, transform


def positive_size(prompt):
    size = int(input(prompt))
    while size <= 0:
        size = int(input("Введите положительный размер: "))
    return size


def print_matrix(matrix):
    for row in matrix:
        print(*row)


def main():
    rows = positive_size("Количество строк: ")
    columns = positive_size("Количество столбцов: ")
    matrix = []
    for _ in range(rows):
        row = [int(part) for part in input("Строка таблицы: ").split()]
        while len(row) != columns:
            print(f"Неверная длина строки. Чисел должно быть: {columns}")
            row = [int(part) for part in input("Повторите строку: ").split()]
        matrix.append(row)

    print("Суммы строк:", row_sums(matrix))
    print("Суммы столбцов:", column_sums(matrix))
    size = positive_size("Размер узора: ")
    print("Диагональный узор:")
    print_matrix(diagonal_pattern(size))
    print("Исходная таблица:")
    print_matrix(matrix)
    print("Новая таблица:")
    print_matrix(transform(matrix))


if __name__ == "__main__":
    main()
