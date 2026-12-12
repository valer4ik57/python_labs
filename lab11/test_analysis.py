import json
from pathlib import Path
from tempfile import TemporaryDirectory

from analysis import completed_by_leaders, completion_counts, select_tasks, top_users, validate_todos
from main import save_json

folder = Path(__file__).resolve().parent
with (folder / "todos.json").open(encoding="utf-8") as file:
    todos = json.load(file)
validate_todos(todos)

counts = completion_counts(todos)
assert counts == {5: 2, 10: 2}
assert top_users(counts) == [5, 10]
leaders = completed_by_leaders(todos, top_users(counts))
assert [item["id"] for item in leaders] == [1, 3, 4, 5]
assert completion_counts([]) == {}
assert top_users({}) == []
assert completed_by_leaders([], []) == []

incomplete = [todos[1]]
assert completion_counts(incomplete) == {5: 0}
assert top_users(completion_counts(incomplete)) == []
assert completed_by_leaders(incomplete, []) == []
assert top_users(completion_counts(todos[:3] + todos[4:])) == [5]
assert completion_counts(todos[1:4]) == {5: 0, 10: 2}
assert top_users({10: 1, 2: 1, 20: 0}) == [2, 10]

original = [task.copy() for task in todos]
selected = select_tasks(todos, 5)
assert [item["id"] for item in selected] == [2]
assert select_tasks(todos, 99) == []
assert select_tasks([todos[0]], 5) == []
assert todos == original

bad_data = (
    {}, [None], [todos[0], todos[0]],
    [{"id": 1, "title": "Задача", "completed": True}],
    [dict(todos[0], completed="false")], [dict(todos[0], id=True)],
    [dict(todos[0], title="  ")], [dict(todos[0], userId=0)],
)
for data in bad_data:
    try:
        validate_todos(data)
    except ValueError:
        pass
    else:
        assert False, f"Приняты неверные данные: {data}"

with TemporaryDirectory() as directory:
    for file_name, data in (("leaders.json", leaders), ("selected.json", selected)):
        path = Path(directory) / file_name
        save_json(path, data)
        with path.open(encoding="utf-8") as file:
            assert json.load(file) == data
print("Проверки JSON пройдены")
