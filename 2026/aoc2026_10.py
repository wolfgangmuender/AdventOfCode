import os
import math
import time
from copy import deepcopy

from pseudo_matrix import PseudoMatrix

TEST_SOLUTION1 = 48384
TEST_SOLUTION2 = 0


def solve(puzzle_input):
    regions = []
    region = PseudoMatrix()
    for line in puzzle_input:
        if line:
            region.append_row(line)
        else:
            regions.append(region)
            region = PseudoMatrix()
    regions.append(region)

    steps = [find_shortest_paths(region) for region in regions]

    return math.prod(steps), 0

def find_shortest_paths(region):
    total_steps = 0

    for x,y in region.iter():
        if region[x,y] == "@":
            total_steps += find_shortest_path(region, x, y)

    print(total_steps)

    return total_steps


def find_shortest_path(region, x, y):
    min_instructions = region.get_width() * region.get_height()

    paths = [[tuple([x,y])]]
    while paths:
        path = paths.pop(0)
        if len(path) > min_instructions:
            continue

        head = path[-1]
        for xn,yn in region.iter_direct_neighbours(head[0], head[1]):
            curr = tuple([xn,yn])
            if curr in path:
                continue
            if region[xn,yn] == "S":
                instructions = len(path)
                if instructions < min_instructions:
                    print(path)
                    min_instructions = instructions
            elif region[xn,yn] == ".":
                new_path = deepcopy(path)
                new_path.append(curr)
                paths.append(new_path)
            else:
                continue

    return min_instructions


def main():
    test_input_file = "input/" + os.path.basename(__file__).replace("aoc", "testinput").replace("py", "txt")
    test_input_file2 = test_input_file.replace(".txt", "-2.txt")
    if os.path.isfile(test_input_file):
        start = time.time()
        with open(test_input_file) as f:
            content1 = f.read().splitlines()
        if os.path.isfile(test_input_file2):
            with open(test_input_file2) as f:
                content2 = f.read().splitlines()
            solution1, _ = solve(content1)
            _, solution2 = solve(content2)
        else:
            solution1, solution2 = solve(content1)
        if solution1 != TEST_SOLUTION1:
            print(f"TEST solution 1 '{solution1}' not correct!")
            return
        if solution2 != TEST_SOLUTION2:
            print(f"TEST solution 2 '{solution2}' not correct!")
            return
        end = time.time()
        print_diff(end - start, True)
    else:
        open(test_input_file, 'a').close()

    input_file = "input/" + os.path.basename(__file__).replace("aoc", "input").replace("py", "txt")
    if os.path.isfile(input_file):
        with open(input_file) as f:
            content = f.read().splitlines()
        start = time.time()
        solution1, solution2 = solve(content)
        print("Solution 1: {}".format(solution1))
        print("Solution 2: {}".format(solution2))
        end = time.time()
        print_diff(end - start, False)
    else:
        open(input_file, 'a').close()


def print_diff(diff, is_test):
    prefix = "TEST " if is_test else ""
    if diff >= 1:
        print("The {}solutions took {}s".format(prefix, round(diff)))
    else:
        print("The {}solutions took {}ms".format(prefix, round(diff * 1000)))


if __name__ == "__main__":
    main()
