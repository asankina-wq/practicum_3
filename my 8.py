import math
a = int(input("Введите сторону a: "))
b = int(input("Введите сторону b: "))
c = int(input("Введите сторону c: "))
A = math.degrees(math.acos((b*b + c*c - a*a)/(2*b*c)))
B = math.degrees(math.acos((a*a + c*c - b*b)/(2*a*c)))
C = 180 - A - B
print(f"Первый угол = {A}, второй = {B}, третий = {C}")