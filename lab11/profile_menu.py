import json
from pathlib import Path

from fetch_profile import main as online_profile, print_profile


def main():
    print("1. GitHub\n2. Локальный пример")
    choice = input("Источник: ").strip()
    if choice == "1":
        online_profile()
    elif choice == "2":
        path = Path(__file__).resolve().parent / "profile_sample.json"
        try:
            with path.open(encoding="utf-8") as file:
                print_profile(json.load(file))
        except (OSError, ValueError, KeyError, TypeError) as error:
            print(f"Не удалось прочитать локальный профиль: {error}")
    else:
        print("Неизвестный источник")


if __name__ == "__main__":
    main()
