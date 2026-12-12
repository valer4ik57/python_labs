from pathlib import Path
from tempfile import TemporaryDirectory

from files_lab import read_matrix, selected_sum

with TemporaryDirectory() as directory:
    path = Path(directory) / "matrix.txt"
    for text, expected in (
        ("1 2\n 7 -1\n", [[7, -1]]),
        ("1 1\n0", [[0]]),
        ("2 3\n1 -2 3\n4 0 -6\n", [[1, -2, 3], [4, 0, -6]]),
    ):
        path.write_text(text, encoding="utf-8")
        assert read_matrix(path) == expected

    for text, expected_line in (
        ("", 1),
        ("0 3\n", 1),
        ("1 2\n1\n", 2),
        ("1 2\n1 x\n", 2),
        ("1 1\n1\n2\n", 3),
        ("2 1\n1\n", 3),
        ("1 1\n1\n\n", 3),
        ("1 1\n \n", 2),
    ):
        path.write_text(text, encoding="utf-8")
        try:
            read_matrix(path)
        except ValueError as error:
            assert f"Строка {expected_line}:" in str(error)
        else:
            assert False, "Ошибка формата не обнаружена"

    path.unlink()
    try:
        read_matrix(path)
    except FileNotFoundError:
        pass
    else:
        assert False, "Отсутствие файла не обнаружено"

assert selected_sum([[1, -2, 3], [4, 0, -6]]) == 1
assert selected_sum([[0, -2, 2]]) == 0
assert selected_sum([[-3]]) == -3
print("Проверки файлов пройдены")
