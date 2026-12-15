from enum import Enum

class Waypoint(Enum):
    r = 0
    o = 1
    y = 2
    g = 3
    b = 4
    v = 5

def day2part1():
    with open("inputs/day2.txt") as f:
        line = f.readline()
    moves = 0
    curr = 0
    for char in line:
        dest=Waypoint[char].value
        if dest == curr:
            moves += 6
        else:
            dist = dest-curr
            if dist<0:
                dist+=6
            moves += dist
        curr = dest

    print(moves)

# def day2part2():

day2part1()
# day2part2()
