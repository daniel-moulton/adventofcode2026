from enum import Enum


## Ordered for part 2 (descending order of distance from r (0 gets treated as 6))
class Waypoint(Enum):
    r = 0
    v = 5
    b = 4
    g = 3
    y = 2
    o = 1


def day2part1():
    with open("inputs/day2.txt") as f:
        line = f.readline()
    moves = 0
    curr = 0
    for char in line:
        dest = Waypoint[char].value
        if dest == curr:
            moves += 6
        else:
            moves += (dest - curr) % 6
        curr = dest

    print(moves)


def day2part2():
    with open("inputs/day2.txt") as f:
        line = f.readline()
    point_dict = {}
    for char in line:
        if char in point_dict:
            point_dict[char] = point_dict.get(char) + 1
        else:
            point_dict[char] = 1

    dist = 0
    curr = 0
    prev = 0
    for x in Waypoint:
        curr = x.value
        point = x.name
        dict_count = point_dict.get(point)
        if dict_count is None:
            continue
        dist += (dict_count-1)*6
        if prev == curr:
            dist += 6
        else:
            dist += (curr - prev) % 6
        prev = curr

    print(dist)


day2part1()
day2part2()
