COLORS = ["black", "brown", "red", "orange", "yellow", "green",
         "blue", "violet", "grey", "white"]

def value(colors):
    result = 0

    for index, items in enumerate(colors):
        if index > 1:
            break
        result = result * 10 + COLORS.index(items)
    return result