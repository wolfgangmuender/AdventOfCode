import math
import os
import time

TEST_SOLUTION1 = 4268
TEST_SOLUTION2 = 35332647


def solve(puzzle_input):
    buttons = puzzle_input[0].split(" ")
    print(buttons)

    all_numbers = get_all_reachable_numbers(0, buttons, 0)
    all_numbers2 = get_all_reachable_numbers2(buttons)

    return sum(all_numbers), sum(all_numbers2)


def get_all_reachable_numbers(curr, buttons, i):
    reachable_numbers = set()
    if i < 3:
        for button in buttons:
            next_val = apply_button(curr, button)
            reachable_numbers.add(next_val)
            reachable_numbers |= get_all_reachable_numbers(next_val, buttons, i + 1)

    return reachable_numbers


def get_all_reachable_numbers2(buttons):
    reachable_numbers = {0}
    currs = {0}

    while currs:
        curr = currs.pop()
        for button in buttons:
            next_val = apply_button(curr, button)
            if next_val > 9999:
                continue

            if next_val not in reachable_numbers:
                currs.add(next_val)
            reachable_numbers.add(next_val)

    return reachable_numbers


def apply_button(curr, button):
    if button == "[bksp]":
        return math.floor(curr / 10)
    elif button == "[oct]":
        return int(str(oct(curr))[2:])
    elif "->" in button:
        a, b = button[1:-1].split("->")
        return int(str(curr).replace(a, b))
    elif "/" in button:
        return math.floor(curr / int(button[2:-1]))
    elif "*" in button:
        return curr * int(button[2:-1])
    else:
        return int(str(curr) + button[1:-1])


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
