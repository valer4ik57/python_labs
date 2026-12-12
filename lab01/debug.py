first = "2"
second = "3"
print("А. Типы до преобразования:", type(first).__name__, type(second).__name__)
first = int(first)
second = int(second)
print("А. Типы после преобразования:", type(first).__name__, type(second).__name__)
print("А. Сумма:", first + second)

age = input("Возраст: ")
print("Б. Тип до преобразования:", type(age).__name__)
age = int(age)
print("Б. Тип после преобразования:", type(age).__name__)
print("Б. Возраст через год:", age + 1)

first = 4
second = 7
third = 10
average = (first + second + third) / 3
print("В. Среднее:", average)
