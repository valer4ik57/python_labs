numbers = [int(part) for part in input("Целые числа через пробел: ").split()]
transformed = [abs(number) for number in numbers]
print(f"Исходный список: {numbers}")
print(f"Новый список: {transformed}")
