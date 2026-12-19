def day3part1():
    with open("inputs/day3.txt") as f:
        lines = f.readlines()

    count = 0
    rows = len(lines)
    cols = len(lines[0])
    for y, line in enumerate(lines):
        for x, char in enumerate(line):
            if char != "#":
                continue

            count += getNumSquares(lines, y, x, rows, cols)
    print(count)


def getNumSquares(lines, y, x, rows, cols):
    x_dist = cols - x - 1
    y_dist = rows - y - 1
    dist = min(x_dist, y_dist)
    count = 0
    for i in range(dist):
        if lines[y+i+1][x] != "#" or lines[y][x+i+1] != "#" or lines[y+i+1][x+i+1] != "#":
            continue
        count += 1

    return (count)


day3part1()
