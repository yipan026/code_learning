def steps(number):
    num_iter = 0
    
    if number <= 0:
        raise ValueError("Only positive integers are allowed")
    while number != 1:
        if number % 2 == 0:
            number = number / 2
        else:
            number = number * 3 + 1
        num_iter = num_iter + 1
    return num_iter
