numbers = [int(part) for part in input("Целые числа через пробел: ").split()]
if not numbers:
    print("Нет данных")
else:
    maximum = max(numbers)
    print([index for index, value in enumerate(numbers) if value == maximum])
