def validate_record(record):
    if not isinstance(record, dict):
        raise ValueError("Запись должна быть объектом")
    record_id = record.get("id")
    if type(record_id) is not int or record_id <= 0:
        raise ValueError("ID должен быть положительным целым числом")
    for field in ("title", "category"):
        value = record.get(field)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{field} должно быть непустой строкой")
    amount = record.get("amount")
    if type(amount) is not int or amount < 0:
        raise ValueError("Количество порций должно быть целым числом от 0")
    if type(record.get("completed")) is not bool:
        raise ValueError("Статус должен быть true или false")


def validate_records(records):
    """Проверяет список. При ошибке поднимает ValueError, список не меняет."""
    if not isinstance(records, list):
        raise ValueError("В файле должен быть список записей")

    ids = set()
    for number, record in enumerate(records, start=1):
        try:
            validate_record(record)
        except ValueError as error:
            raise ValueError(f"Запись {number}: {error}") from None
        record_id = record["id"]
        if record_id in ids:
            raise ValueError(f"Повторяется ID {record_id}")
        ids.add(record_id)


def add_record(records, title, category, amount):
    """Добавляет запись в список и возвращает её. При неверных данных — ValueError."""
    record = {
        "id": max((item["id"] for item in records), default=0) + 1,
        "title": title,
        "category": category,
        "amount": amount,
        "completed": False,
    }
    validate_record(record)
    record["title"] = title.strip()
    record["category"] = category.strip()
    records.append(record)
    return record


def find_records(records, query):
    """Возвращает найденные записи в исходном порядке. Список не меняет."""
    query = query.strip().casefold()
    if not query:
        raise ValueError("Поисковый запрос пуст")
    return [record for record in records if query in record["title"].casefold()]


def find_by_id(records, record_id):
    """Возвращает запись с нужным ID или None. Список не меняет."""
    for record in records:
        if record["id"] == record_id:
            return record
    return None


def set_completed(records, record_id, completed):
    """Меняет статус записи и возвращает True. При неизвестном ID — False."""
    record = find_by_id(records, record_id)
    if record is None:
        return False
    record["completed"] = completed
    return True


def delete_record(records, record_id):
    """Удаляет запись и возвращает True. При неизвестном ID — False."""
    for index, record in enumerate(records):
        if record["id"] == record_id:
            del records[index]
            return True
    return False


def statistics(records):
    """Возвращает количества и суммы по категориям. Список не меняет."""
    completed = 0
    totals = {}
    for record in records:
        category = record["category"].strip()
        totals[category] = totals.get(category, 0) + record["amount"]
        if record["completed"]:
            completed += 1
    return {
        "count": len(records),
        "completed": completed,
        "pending": len(records) - completed,
        "amount": sum(totals.values()),
        "categories": totals,
    }
