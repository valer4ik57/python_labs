load = int(input("Загрузка процессора, %: "))

if load < 0 or load > 100:
    print("Ошибка диапазона")
elif load < 30:
    print("Низкая")
elif load < 70:
    print("Средняя")
else:
    print("Высокая")
