"""
sides detection, sides = list that include 3 elements as sides
"""

def isvalid(sides):
    if sides.count(0) > 0:
        return False
    if sides[0] + sides[1] >= sides[2] and\
        sides[1] + sides[2] >= sides[0] and\
        sides[0] + sides[2] >= sides[1]:
        return True
    return False

def equilateral(sides):
    if isvalid(sides) and sides.count(sides[0]) == 3:
        return True
    return False


def isosceles(sides):
    if isvalid(sides) and (sides.count(sides[0]) >= 2 or sides.count(sides[1]) >= 2):
        return True
    return False


def scalene(sides):
    if isvalid(sides) and (sides[0] != sides[1]\
        and sides[1] != sides[2] and sides[0] != sides[2]):
        return True
    return False
