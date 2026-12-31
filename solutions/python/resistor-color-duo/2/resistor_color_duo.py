COLORS = ["black", "brown", "red", "orange", "yellow", "green",
         "blue", "violet", "grey", "white"]

def value(colors):
    result = 0

    for color in colors[:2]:
        result = result * 10 + COLORS.index(color)
    return result