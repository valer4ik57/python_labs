import json
from pathlib import Path

from analysis import completed_by_leaders, completion_counts, select_tasks, top_users, validate_todos


def read_user_id():
    while True:
        try:
            user_id = int(input("ID пользователя: "))
        except ValueError:
            print("Введите целое число")
        else:
            if user_id > 0:
                return user_id
            print("Введите число больше нуля")


def save_json(path, data):
    with path.open("w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
        file.write("\n")


def main():
    folder = Path(__file__).resolve().parent
    try:
        with (folder / "todos.json").open(encoding="utf-8") as file:
            todos = json.load(file)
        validate_todos(todos)

        counts = completion_counts(todos)
        leaders = top_users(counts)
        print("Выполнено по пользователям:", counts)
        print("Лидеры:", leaders)
        selected = select_tasks(todos, read_user_id())
        save_json(folder / "leaders.json", completed_by_leaders(todos, leaders))
        save_json(folder / "selected.json", selected)
        print("Выбранные задачи:", [task["id"] for task in selected])
    except FileNotFoundError as error:
        print(f"Файл не найден: {error.filename}")
    except UnicodeError:
        print("Не удалось прочитать JSON в UTF-8")
    except json.JSONDecodeError as error:
        print(f"Ошибка JSON в строке {error.lineno}, столбце {error.colno}")
    except ValueError as error:
        print(f"Ошибка структуры: {error}")
    except OSError as error:
        print(f"Ошибка доступа: {error}")


if __name__ == "__main__":
    main()
