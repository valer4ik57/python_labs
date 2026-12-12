year = int(input("Год: "))
if year < 1 or year > 9999:
    print("Введите год от 1 до 9999")
elif year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    print("да")
else:
    print("нет")
