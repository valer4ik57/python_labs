import json
from pathlib import Path

from logic import add_record, delete_record, find_by_id, find_records, set_completed, statistics
from storage import load_records, save_records

MENU = """\nПлан приготовления блюд
1. Показать блюда
2. Добавить блюдо
3. Найти блюдо
4. Изменить статус
5. Удалить блюдо
6. Показать статистику
7. Сохранить
8. Выйти"""


def read_text(prompt):
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("Введите непустой текст")


def read_integer(prompt, minimum):
    while True:
        try:
            number = int(input(prompt))
        except ValueError:
            print("Введите целое число")
        else:
            if number >= minimum:
                return number
            print(f"Введите число не меньше {minimum}")


def record_line(record):
    status = "приготовлено" if record["completed"] else "не приготовлено"
    return (f"{record['id']} | {record['title']} | {record['category']} | "
            f"порций: {record['amount']} | {status}")


def show_records(records, empty_message="Нет записей"):
    if not records:
        print(empty_message)
    for record in sorted(records, key=lambda record: record["id"]):
        print(record_line(record))


def add_dish(records):
    title = read_text("Название: ")
    category = read_text("Категория: ")
    amount = read_integer("Количество порций: ", 0)
    record = add_record(records, title, category, amount)
    print(f"Блюдо добавлено, ID {record['id']}")


def change_status(records):
    record_id = read_integer("ID блюда: ", 1)
    if find_by_id(records, record_id) is None:
        print("Блюдо с таким ID не найдено")
        return
    while True:
        choice = input("1 — приготовлено, 2 — не приготовлено: ").strip()
        if choice in ("1", "2"):
            set_completed(records, record_id, choice == "1")
            print("Статус обновлён")
            return
        print("Введите 1 или 2")


def remove_dish(records):
    record_id = read_integer("ID блюда: ", 1)
    if find_by_id(records, record_id) is None:
        print("Блюдо с таким ID не найдено")
    elif input("Удалить блюдо? ").strip().lower() == "да":
        delete_record(records, record_id)
        print("Блюдо удалено")
    else:
        print("Удаление отменено")


def show_statistics(records):
    result = statistics(records)
    print(f"Всего блюд: {result['count']}")
    print(f"Приготовлено: {result['completed']}")
    print(f"Не приготовлено: {result['pending']}")
    print(f"Всего порций: {result['amount']}")
    for category, total in sorted(result["categories"].items()):
        print(f"{category}: {total}")


def save(path, records):
    try:
        save_records(path, records)
    except (OSError, ValueError) as error:
        print(f"Не удалось сохранить данные: {error}")
        return False
    print("Данные сохранены")
    return True


def confirm_exit(path, records):
    while True:
        answer = input("Сохранить перед выходом? (да/нет): ").strip().lower()
        if answer == "да":
            return save(path, records)
        if answer == "нет":
            return True
        print("Введите да или нет")


def main():
    path = Path(__file__).resolve().parent / "data.json"
    try:
        records = load_records(path)
    except FileNotFoundError:
        print("Файл data.json отсутствует. Список пока пуст")
        records = []
    except UnicodeError:
        print("Не удалось прочитать data.json в UTF-8")
        return
    except json.JSONDecodeError as error:
        print(f"Ошибка JSON в строке {error.lineno}, столбце {error.colno}")
        return
    except (OSError, ValueError) as error:
        print(f"Не удалось загрузить данные: {error}")
        return

    while True:
        print(MENU)
        command = input("Команда: ").strip()
        if command == "1":
            show_records(records)
        elif command == "2":
            add_dish(records)
        elif command == "3":
            query = read_text("Поиск по названию: ")
            show_records(find_records(records, query), "Ничего не найдено")
        elif command == "4":
            change_status(records)
        elif command == "5":
            remove_dish(records)
        elif command == "6":
            show_statistics(records)
        elif command == "7":
            save(path, records)
        elif command == "8":
            if confirm_exit(path, records):
                break
        else:
            print("Неизвестная команда")


if __name__ == "__main__":
    main()
