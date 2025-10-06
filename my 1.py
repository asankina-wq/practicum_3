bit = input("Введите стоимость биткоина в рублях: ")
def get_third_number_end(bit):
    if len(bit) < 3:
        return ("Число слишком маленькое")
    return bit[-3]
print("Третья цифра с конца:", get_third_number_end(bit))