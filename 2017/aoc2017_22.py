import math
import os
import time

from pseudo_matrix import PseudoMatrix

TEST_SOLUTION1 = 5587
TEST_SOLUTION2 = 2511944


def solve(puzzle_input):
    the_map = PseudoMatrix(".")
    for line in puzzle_input:
        the_map.append_row(line)

    return burst(the_map.copy(), 10000, False), burst(the_map.copy(), 10000000, True)


def burst(the_map, num_iterations, is_evolved):
    m = math.floor(the_map.get_width() / 2)

    num_infections = 0
    curr = [m, m, 1]
    for i in range(num_iterations):
        status = the_map[curr[0], curr[1]]
        if status == ".":
            curr[2] = (curr[2] - 1) % 4
            if is_evolved:
                the_map[curr[0], curr[1]] = "W"
            else:
                the_map[curr[0], curr[1]] = "#"
                num_infections += 1
        elif status == "#":
            curr[2] = (curr[2] + 1) % 4
            if is_evolved:
                the_map[curr[0], curr[1]] = "F"
            else:
                the_map[curr[0], curr[1]] = "."
        elif status == "W":
            the_map[curr[0], curr[1]] = "#"
            num_infections += 1
        elif status == "F":
            curr[2] = (curr[2] -2) % 4
            the_map[curr[0], curr[1]] = "."
        else:
            raise Exception("Whoot?")

        if curr[2] == 0:
            curr[0] = curr[0] - 1
        elif curr[2] == 1:
            curr[1] = curr[1] - 1
        elif curr[2] == 2:
            curr[0] = curr[0] + 1
        elif curr[2] == 3:
            curr[1] = curr[1] + 1
        else:
            raise Exception("Whoot?")

    return num_infections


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
