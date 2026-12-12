from decimal import Decimal

first_count = int(input("Количество роз: "))
first_price = Decimal(input("Цена розы, руб.: "))
second_count = int(input("Количество тюльпанов: "))
second_price = Decimal(input("Цена тюльпана, руб.: "))
delivery = Decimal(input("Стоимость доставки, руб.: "))
percent = Decimal(input("Скидка на товары, %: "))
paid = Decimal(input("Внесено, руб.: "))

goods_cost = first_count * first_price + second_count * second_price
discount = goods_cost * percent / 100
total = goods_cost - discount + delivery

print(f"Скидка: {discount:.2f}")
print(f"Сумма со скидкой и доставкой: {total:.2f}")
print(f"Сдача: {paid - total:.2f}")
