N = float(input("Введите угол N: "))
hours = int(N // 30)
minutes = int((N / 30 - hours) * 60)
print(f" {hours} ч, {minutes} мин")