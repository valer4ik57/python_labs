from collections_lab import all_topics, common_topics, ranked_totals, titles_in_category
from collections_lab import totals_by_category, word_counts

assert word_counts("Python, python! SQL") == {"python": 2, "sql": 1}
assert word_counts("!!!") == {}
assert word_counts("") == {}

first = ["python", "sql", "python"]
second = ["sql", "git"]
assert common_topics(first, second) == ["sql"]
assert all_topics(first, second) == ["git", "python", "sql"]
assert common_topics([], first) == []
assert all_topics(first, []) == ["python", "sql"]

records = [
    {"title": "A", "category": "основное", "amount": 4},
    {"title": "B", "category": "дополнительное", "amount": 2},
    {"title": "C", "category": "основное", "amount": 3},
]
original = [record.copy() for record in records]
assert totals_by_category(records) == {"основное": 7, "дополнительное": 2}
assert titles_in_category(records, "основное") == ["A", "C"]
assert titles_in_category(records, "нет") == []
assert totals_by_category([]) == {}
assert records == original

assert ranked_totals(records) == [("основное", 7), ("дополнительное", 2)]
assert ranked_totals([
    {"category": "обед", "amount": 6},
    {"category": "десерт", "amount": 6},
]) == [("десерт", 6), ("обед", 6)]
print("Проверки коллекций пройдены")
