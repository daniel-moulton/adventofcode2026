import math


def day1part1():
    with open("inputs/day1.txt") as f:
        lines = f.readlines()

    lines = map(lambda s: s.strip(), lines)
    lines = list(map(int, lines))
    nums = {}
    for line in lines:
        if line in nums:
            nums[line] = nums.get(line) + 1
        else:
            nums[line] = 1

    most_common = sorted(nums, key=nums.get, reverse=True)
    top_three = most_common[:3]
    ans = math.prod(top_three)
    return ans


def day1part2():
    with open("inputs/day1.txt") as f:
        lines = f.readlines()

    lines = map(lambda s: s.strip(), lines)
    lines = list(map(int,lines))
    nums = {}
    for line in lines:
        if line in nums:
            nums[line] = nums.get(line) + 1
        else:
            nums[line] = 1

    least_common = sorted(nums, key=nums.get)
    top_three = least_common[:3]
    ans = math.prod(top_three)
    return ans

print(day1part1())
print(day1part2())
