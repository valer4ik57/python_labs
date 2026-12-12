import json
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen


def fetch_profile(login):
    login = login.strip()
    if not login:
        raise ValueError("Нужен логин GitHub")
    address = f"https://api.github.com/users/{quote(login, safe='')}"
    headers = {"User-Agent": "python-course-lab11", "Accept": "application/vnd.github+json"}
    request = Request(address, headers=headers, method="GET")
    with urlopen(request, timeout=10) as response:
        profile = json.loads(response.read().decode("utf-8"))
    if not isinstance(profile, dict) or not isinstance(profile.get("login"), str):
        raise ValueError("В ответе нет логина пользователя")
    return profile


def print_profile(profile):
    print(f"Логин: {profile['login']}")


def main():
    try:
        profile = fetch_profile(input("Логин GitHub: "))
        path = Path(__file__).resolve().parent / "profile.json"
        with path.open("w", encoding="utf-8") as file:
            json.dump(profile, file, ensure_ascii=False, indent=2)
            file.write("\n")
    except HTTPError as error:
        print(f"HTTP {error.code}")
    except (URLError, TimeoutError):
        print("Не удалось получить ответ по сети")
    except ValueError as error:
        print(f"Ошибка данных: {error}")
    except OSError as error:
        print(f"Ошибка доступа: {error}")
    else:
        print_profile(profile)
        print("Профиль сохранён в profile.json")


if __name__ == "__main__":
    main()
