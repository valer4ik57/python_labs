numbers = [int(part) for part in input("Целые числа через пробел: ").split()]
if not numbers:
    print("Нет данных")
else:
    total = sum(numbers)
    print(f"Количество: {len(numbers)}")
    print(f"Сумма: {total}")
    print(f"Минимум: {min(numbers)}")
    print(f"Максимум: {max(numbers)}")
    print(f"Среднее: {total / len(numbers):.2f}")
