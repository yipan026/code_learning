
def standard_list(isbn):
    cleaned = isbn.replace("-", "").upper()

    digits = []
    if len(cleaned) != 10:
        return None
    for index, cha in enumerate(cleaned):
        if cha.isdigit():
            digits.append(int(cha))
        elif not cha.isdigit() and index == 9 and cha == "X":
            digits.append(10)
        else:
            return None
    return digits

def is_valid(isbn):
    digits = standard_list(isbn)

    total = 0
    mul = 10

    if digits is None:
        return False
    for item in digits:
        total += item * mul
        mul -= 1
    
    return total % 11 == 0
