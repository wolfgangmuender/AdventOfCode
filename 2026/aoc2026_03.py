import os
import time

from pseudo_matrix import PseudoMatrix

TEST_SOLUTION1 = 1
TEST_SOLUTION2 = 5


def solve(puzzle_input):
    trees = PseudoMatrix(".")
    for line in puzzle_input:
        trees.append_row(line)

    aligned_squares = 0
    rotated_squares = 0
    for x, y in trees.iter():
        aligned_squares += count_aligned_squares(trees, x, y)
        rotated_squares += count_rotated_squares(trees, x, y)

    return aligned_squares, rotated_squares


def count_aligned_squares(trees, x, y):
    if trees[x, y] != "#":
        return 0

    count = 0
    max_edge_len = min(trees.get_width() - x, trees.get_height() - y)
    for edge_len in range(1, max_edge_len):
        if trees[x, y] == trees[x + edge_len, y] == trees[x, y + edge_len] == trees[x + edge_len, y + edge_len]:
            count += 1

    return count


def count_rotated_squares(trees, x, y):
    if trees[x, y] != "#":
        return 0

    count = 0
    for dx in range(1, trees.get_width() - x):
        for dy in range(0, trees.get_height() - y):
            if trees[x, y] == trees[x + dx, y + dy] == trees[x + dx - dy, y + dy + dx] == trees[x - dy, y + dx]:
                count += 1

    return count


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
