first_subject = input("Первый предмет: ")
first_count = int(input("Занятий по первому предмету за неделю: "))
first_duration = int(input("Длительность первого занятия, мин: "))
second_subject = input("Второй предмет: ")
second_count = int(input("Занятий по второму предмету за неделю: "))
second_duration = int(input("Длительность второго занятия, мин: "))
available_hours = float(input("Доступное время за неделю, ч: "))

first_minutes = first_count * first_duration
second_minutes = second_count * second_duration
total_minutes = first_minutes + second_minutes
total_hours = total_minutes / 60

if first_count < 0 or second_count < 0 or first_duration <= 0 or second_duration <= 0:
    print("Проверьте количество и длительность занятий")
elif available_hours < total_hours:
    print("Времени меньше, чем нужно для занятий")
else:
    print(f"{first_subject}: {first_minutes} мин")
    print(f"{second_subject}: {second_minutes} мин")
    print(f"Общая нагрузка: {total_minutes} мин, или {total_hours:.2f} ч")
    print(f"Свободное время: {available_hours - total_hours:.2f} ч")
    print(f"Нагрузка за четыре недели: {total_hours * 4:.2f} ч")
