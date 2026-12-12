import json
from pathlib import Path
from tempfile import NamedTemporaryFile

from logic import validate_records


def load_records(path):
    """Возвращает проверенный список. Ошибки чтения передаёт вызывающему коду."""
    with open(path, encoding="utf-8") as file:
        records = json.load(file)
    validate_records(records)
    return records


def save_records(path, records):
    """Сохраняет список в JSON. При ошибке записи прежний файл остаётся на месте."""
    validate_records(records)
    path = Path(path)
    temporary_path = None
    try:
        with NamedTemporaryFile(dir=path.parent, mode="w", encoding="utf-8", delete=False) as file:
            temporary_path = Path(file.name)
            json.dump(records, file, ensure_ascii=False, indent=2)
            file.write("\n")
        temporary_path.replace(path)
    finally:
        if temporary_path is not None:
            temporary_path.unlink(missing_ok=True)
