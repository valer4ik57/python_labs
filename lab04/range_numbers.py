first = int(input("Начало: "))
last = int(input("Конец: "))

step = 1
if first > last:
    step = -1
for number in range(first, last + step, step):
    print(number)
