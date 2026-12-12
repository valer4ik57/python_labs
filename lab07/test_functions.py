from functions import average, is_palindrome, normalize_text, select_numbers, sum_digits

assert sum_digits(0) == 0
assert sum_digits(507) == 12
assert sum_digits(-507) == 12
assert average([]) is None
assert average([2, 4, 6]) == 4
assert abs(average([1, 2]) - 1.5) < 1e-9
assert normalize_text("  ПРИВЕТ\t  Мир  ") == "привет мир"
assert normalize_text("   ") == ""

assert select_numbers([-5, 0, 2, 5], 2) == [2]
assert select_numbers([], 2) == []
assert select_numbers([1, 3], 2) == []
assert select_numbers([-1, 0, 1], 0) == [0]
numbers = [1, 2, 3, 2]
original = numbers.copy()
assert select_numbers(numbers, 2) == [2, 2]
assert numbers == original

assert is_palindrome("А роза упала на лапу Азора")
assert is_palindrome("а ")
assert not is_palindrome("   ")
assert not is_palindrome("А!")
print("Проверки функций пройдены")
