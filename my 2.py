sec = int(input("Введите количество секунд: "))
if 1 <= sec <= 86400:
    hours = sec // 3600
    minutes = (sec % 3600) // 60
    seconds = sec % 60
else:
    print("Введите другое значение: ")
print(f"{hours} часов, {minutes} минут, {seconds} секунд")