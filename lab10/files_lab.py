def read_matrix(path):
    with open(path, encoding="utf-8") as file:
        header = file.readline().split()
        if len(header) != 2:
            raise ValueError("Строка 1: нужны два размера")
        try:
            row_count, column_count = map(int, header)
        except ValueError:
            raise ValueError("Строка 1: размеры должны быть целыми") from None
        if row_count <= 0 or column_count <= 0:
            raise ValueError("Строка 1: размеры должны быть положительными")

        matrix = []
        for line_number, line in enumerate(file, start=2):
            if line_number > row_count + 1:
                raise ValueError(f"Строка {line_number}: лишняя строка")
            parts = line.split()
            if len(parts) != column_count:
                raise ValueError(f"Строка {line_number}: нужно {column_count} чисел")
            try:
                row = [int(part) for part in parts]
            except ValueError:
                raise ValueError(f"Строка {line_number}: нужны целые числа") from None
            matrix.append(row)

    if len(matrix) < row_count:
        raise ValueError(f"Строка {len(matrix) + 2}: не хватает строк данных")
    return matrix


def selected_sum(matrix):
    total = 0
    for row in matrix:
        for value in row:
            if abs(value) > 2:
                total += value
    return total
