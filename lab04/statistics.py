count = int(input("Количество чисел: "))
while count < 1:
    count = int(input("Введите количество больше нуля: "))

maximum = int(input("Число: "))
total = maximum
positive_count = 0
if maximum > 0:
    positive_count = 1

for _ in range(count - 1):
    number = int(input("Число: "))
    total += number
    if number > 0:
        positive_count += 1
    if number > maximum:
        maximum = number

print(f"Сумма: {total}")
print(f"Положительных: {positive_count}")
print(f"Максимум: {maximum}")
