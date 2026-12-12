first_room = input("Первая аудитория: ")
second_room = input("Вторая аудитория: ")
print("До обмена:", first_room, second_room)

saved_room = first_room
first_room = second_room
second_room = saved_room
print("После обмена:", first_room, second_room)
