text = input("Текст: ").lower().replace(" ", "")
if not text:
    print("Нет текста")
else:
    is_palindrome = True
    for index in range(len(text) // 2):
        if text[index] != text[-1 - index]:
            is_palindrome = False
            break

    if is_palindrome:
        print("Палиндром")
    else:
        print("Не палиндром")
