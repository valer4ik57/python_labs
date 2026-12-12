from pathlib import Path
from tempfile import TemporaryDirectory

from storage import load_records, save_records

records = [
    {"id": 2, "title": "Сырники", "category": "завтрак", "amount": 4, "completed": True},
    {"id": 4, "title": "Овощной суп", "category": "обед", "amount": 2, "completed": False, "note": None},
]

with TemporaryDirectory() as directory:
    path = Path(directory) / "data.json"
    try:
        load_records(path)
    except FileNotFoundError:
        pass
    else:
        assert False, "Файл ещё не существует"

    save_records(path, [])
    assert load_records(path) == []
    save_records(path, records)
    assert load_records(path) == records
    assert "Сырники" in path.read_text(encoding="utf-8")

    old_data = path.read_bytes()
    try:
        save_records(path, [records[0], records[0]])
    except ValueError:
        assert path.read_bytes() == old_data
    else:
        assert False, "Дубликат ID записан"

    for data in (b"{", b"{}", b"\xff"):
        path.write_bytes(data)
        try:
            load_records(path)
        except ValueError:
            assert path.read_bytes() == data
        else:
            assert False, "Некорректный файл загружен"

    blocked_path = Path(directory) / "folder"
    blocked_path.mkdir()
    try:
        save_records(blocked_path, records)
    except OSError:
        assert blocked_path.is_dir()
        assert set(Path(directory).iterdir()) == {path, blocked_path}
    else:
        assert False, "Ожидалась ошибка записи"

print("Проверки хранения пройдены")
