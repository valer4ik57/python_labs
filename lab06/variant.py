numbers = [int(part) for part in input("Целые числа через пробел: ").split()]
selected = [number for number in numbers if number % 3 == 0]
print(f"Выборка: {selected}")
print(f"Количество: {len(selected)}")
print(f"Сумма: {sum(selected)}")
print(f"Отсортированная копия: {sorted(selected)}")
