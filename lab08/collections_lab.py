def word_counts(text):
    counts = {}
    for word in text.lower().split():
        word = word.strip(".,!?;:")
        if word:
            counts[word] = counts.get(word, 0) + 1
    return counts


def print_counts(counts):
    for word in sorted(counts):
        print(f"{word}: {counts[word]}")


def common_topics(first, second):
    return sorted(set(first) & set(second))


def all_topics(first, second):
    return sorted(set(first) | set(second))


def totals_by_category(records):
    totals = {}
    for record in records:
        category = record["category"]
        totals[category] = totals.get(category, 0) + record["amount"]
    return totals


def titles_in_category(records, category):
    return [record["title"] for record in records if record["category"] == category]


def ranked_totals(records):
    return sorted(totals_by_category(records).items(), key=lambda pair: (-pair[1], pair[0]))


def main():
    print_counts(word_counts(input("Текст: ")))
    first = input("Темы первого студента через пробел: ").split()
    second = input("Темы второго студента через пробел: ").split()
    print("Общие темы:", common_topics(first, second))
    print("Все темы:", all_topics(first, second))

    lesson = {"title": "Практика по Python", "hours": 1}
    lesson["hours"] = 2
    lesson["completed"] = False
    pair = (lesson["title"], lesson["hours"])
    title, hours = pair
    print(f"Занятие: {title}, часов: {hours}")

    recipes = [
        {"title": "Овсяная каша", "category": "завтрак", "amount": 2},
        {"title": "Сырники", "category": "завтрак", "amount": 4},
        {"title": "Тыквенный суп", "category": "обед", "amount": 4},
        {"title": "Овощное рагу", "category": "обед", "amount": 3},
        {"title": "Яблочный пирог", "category": "десерт", "amount": 6},
    ]
    print("Порций по категориям:")
    print_counts(totals_by_category(recipes))
    category = input("Категория: ")
    print(titles_in_category(recipes, category))
    print("Категории по количеству порций:", ranked_totals(recipes))


if __name__ == "__main__":
    main()
