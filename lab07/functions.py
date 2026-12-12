def sum_digits(number):
    number = abs(number)
    total = 0
    while number:
        total += number % 10
        number //= 10
    return total


def average(numbers):
    if not numbers:
        return None
    return sum(numbers) / len(numbers)


def normalize_text(text):
    return " ".join(text.lower().split())


def select_numbers(numbers, threshold):
    return [number for number in numbers if number == threshold]


def is_palindrome(text):
    text = text.lower().replace(" ", "")
    return bool(text) and text == text[::-1]
