def score(x, y):
    span = x ** 2 + y ** 2
    if span <= 1 ** 2:
        return 10
    elif span <= 5 ** 2:
        return 5
    elif span <= 10 ** 2:
        return 1
    return 0
