def row_sums(matrix):
    return [sum(row) for row in matrix]


def column_sums(matrix):
    if not matrix:
        return []
    return [sum(row[column] for row in matrix) for column in range(len(matrix[0]))]


def diagonal_pattern(size):
    pattern = []
    for row in range(size):
        values = []
        for column in range(size):
            if row == column:
                values.append(0)
            elif row < column:
                values.append(1)
            else:
                values.append(2)
        pattern.append(values)
    return pattern


def transform(matrix):
    return [[1 if value == 0 else value for value in row] for row in matrix]
