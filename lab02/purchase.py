price = int(input("Цена тетради, руб.: "))
count = int(input("Количество тетрадей: "))
paid = int(input("Внесено, руб.: "))
cost = price * count
print(f"Стоимость: {cost}")
print(f"Сдача: {paid - cost}")
