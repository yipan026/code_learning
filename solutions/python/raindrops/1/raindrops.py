def convert(number):
    return_str = ""
    if number % 3 != 0 and number % 5 != 0 and number % 7 != 0:
        return str(number)
    if number % 3 == 0:
        return_str = return_str + "Pling"
    if number % 5 == 0:
        return_str = return_str + "Plang"
    if number % 7 == 0:
        return_str = return_str + "Plong"
    return return_str
