from decimal import Decimal

order = input("Название заказа: ")
customer = input("Имя заказчика: ")
first_name = input("Первая позиция: ")
first_count = int(input("Количество: "))
first_price = Decimal(input("Цена за единицу, руб.: "))
second_name = input("Вторая позиция: ")
second_count = int(input("Количество: "))
second_price = Decimal(input("Цена за единицу, руб.: "))
delivery = Decimal(input("Стоимость доставки, руб.: "))
paid = Decimal(input("Внесено, руб.: "))

first_cost = first_count * first_price
second_cost = second_count * second_price
goods_cost = first_cost + second_cost
total = goods_cost + delivery

print(f"\nЗаказ: {order}")
print(f"Заказчик: {customer}")
print(f"{first_name} | {first_count} | {first_price:.2f} | {first_cost:.2f}")
print(f"{second_name} | {second_count} | {second_price:.2f} | {second_cost:.2f}")
print(f"Стоимость товаров: {goods_cost:.2f}")
print(f"Доставка: {delivery:.2f}")
print(f"Всего к оплате: {total:.2f}")
print(f"Количество единиц: {first_count + second_count}")
print(f"Сдача: {paid - total:.2f}")
