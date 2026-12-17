"""
    more pythonic way to solve the problem
    or can use 2^64 - 1 as a O(1) solution
"""
def square(number):
    if number > 64 or number < 1:
        raise ValueError("square must be between 1 and 64")
    return 2 ** (number - 1)


def total():
    return sum(square(number) for number in range(1, 65))
    
