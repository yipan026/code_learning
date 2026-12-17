"""
much easier than c
"""
def is_armstrong_number(number):
    digits = str(number)
    power = len(digits)
    if sum(int(single_digit) ** power for single_digit in digits) == number:
        return True
    return False
    
