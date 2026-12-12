count = int(input("Количество чисел: "))
matches = 0
total = 0
for _ in range(count):
    number = int(input("Число: "))
    if number % 3 == 0:
        matches += 1
        total += number

print(f"Количество кратных 3: {matches}")
print(f"Сумма: {total}")
