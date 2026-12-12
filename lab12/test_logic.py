from logic import add_record, delete_record, find_records, set_completed, statistics, validate_records

records = []
validate_records(records)
assert statistics(records) == {"count": 0, "completed": 0, "pending": 0, "amount": 0, "categories": {}}
assert find_records(records, "суп") == []

first = add_record(records, " Овощной суп ", " обед ", 4)
second = add_record(records, "Овощной суп", "ужин", 2)
assert first == {"id": 1, "title": "Овощной суп", "category": "обед", "amount": 4, "completed": False}
assert second["id"] == 2
assert set_completed(records, 2, True)
assert set_completed(records, 2, True)
assert set_completed(records, 2, False)
assert not second["completed"]
assert set_completed(records, 2, True)
before = [record.copy() for record in records]
assert not set_completed(records, 99, True)
assert not delete_record(records, 99)
assert find_records(records, " СУП ") == [first, second]
assert find_records(records, "каша") == []
assert statistics(records) == {
    "count": 2, "completed": 1, "pending": 1, "amount": 6, "categories": {"обед": 4, "ужин": 2}
}
assert records == before
assert delete_record(records, 1)
assert [record["id"] for record in records] == [2]
assert add_record(records, "Каша", " ужин ", 0)["id"] == 3
assert statistics(records)["categories"] == {"ужин": 2}
validate_records(records)

for data in (
    {}, [None], [first, first], [dict(first, id=True)], [dict(first, id=0)],
    [dict(first, title="  ")], [dict(first, category=4)], [{"id": 1}],
    [dict(first, amount=True)], [dict(first, amount=-1)], [dict(first, amount=1.5)],
    [dict(first, completed=1)],
):
    try:
        validate_records(data)
    except ValueError:
        pass
    else:
        assert False, f"Приняты неверные записи: {data}"

try:
    find_records(records, " ")
except ValueError:
    pass
else:
    assert False, "Пустой запрос принят"

print("Проверки логики пройдены")
