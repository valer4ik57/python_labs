text = input("Текст: ").lower().replace(" ", "")
if not text:
    print("Нет текста")
elif text == text[::-1]:
    print("Палиндром")
else:
    print("Не палиндром")
