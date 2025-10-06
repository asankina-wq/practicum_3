x,y,z = map(int, input( "Введите последовательно через пробел три числа X(руб), Y(коп.) и N(покупок): ").split())
price_in_cop = (x * 100) + y
income = price_in_cop * z
rub = income // 100
cop = income % 100
print(f"{rub} руб., {cop} коп.")