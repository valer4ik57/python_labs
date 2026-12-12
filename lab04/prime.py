number = int(input("Целое число от 2: "))
if number < 2:
    print("Введите число от 2")
else:
    divisor = 2
    while divisor * divisor <= number and number % divisor != 0:
        divisor += 1
    if divisor * divisor > number:
        print("Простое")
    else:
        print("Составное")
