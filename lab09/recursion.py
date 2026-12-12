def factorial(number):
    if number == 0:
        return 1
    return number * factorial(number - 1)


def factorial_loop(number):
    result = 1
    for factor in range(2, number + 1):
        result *= factor
    return result


if __name__ == "__main__":
    assert factorial(0) == 1
    assert factorial(5) == 120
    for number in range(21):
        assert factorial(number) == factorial_loop(number)
    print("Результаты для 0–20 совпали")
