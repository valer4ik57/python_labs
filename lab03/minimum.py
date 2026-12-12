first = int(input("Первое число: "))
second = int(input("Второе число: "))
third = int(input("Третье число: "))

minimum = first
if second < minimum:
    minimum = second
if third < minimum:
    minimum = third
print(minimum)
