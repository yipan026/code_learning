"""
much easier than c
"""
def is_armstrong_number(number):
    digits = str(number)
    power = len(digits)
    if sum(int(d) ** power for d in digits) == number:
        return True
    return False
    
