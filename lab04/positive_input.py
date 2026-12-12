number = int(input("Введите положительное целое число: "))
rejected = 0
while number <= 0:
    rejected += 1
    number = int(input("Введите положительное целое число: "))

print(f"Квадрат: {number ** 2}")
print(f"Отклонено попыток: {rejected}")
