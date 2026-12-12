def validate_todos(data):
    if not isinstance(data, list):
        raise ValueError("Ожидается список задач")

    ids = set()
    for index, task in enumerate(data, start=1):
        if not isinstance(task, dict):
            raise ValueError(f"Задача {index}: ожидается объект")
        for key in ("id", "userId"):
            value = task.get(key)
            if type(value) is not int or value <= 0:
                raise ValueError(f"Задача {index}: {key} должен быть положительным целым")
        title = task.get("title")
        if not isinstance(title, str) or not title.strip():
            raise ValueError(f"Задача {index}: название должно быть непустой строкой")
        if type(task.get("completed")) is not bool:
            raise ValueError(f"Задача {index}: completed должен быть true или false")
        if task["id"] in ids:
            raise ValueError(f"Задача {index}: повторяется id {task['id']}")
        ids.add(task["id"])


def completion_counts(todos):
    counts = {}
    for task in todos:
        user = task["userId"]
        counts.setdefault(user, 0)
        if task["completed"]:
            counts[user] += 1
    return counts


def top_users(counts):
    maximum = max(counts.values(), default=0)
    if maximum == 0:
        return []
    return sorted(user for user, count in counts.items() if count == maximum)


def completed_by_leaders(todos, leaders):
    return [task for task in todos if task["userId"] in leaders and task["completed"]]


def select_tasks(todos, user_id, parameter=None):
    return [task for task in todos if task["userId"] == user_id and task["id"] % 2 == 0]
