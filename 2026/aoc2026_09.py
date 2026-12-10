import os
import time

from pseudo_matrix import PseudoMatrix

TEST_SOLUTION1 = 1853455
TEST_SOLUTION2 = 2663193


def solve(puzzle_input):
    mainboard = PseudoMatrix("#")
    for line in puzzle_input:
        mainboard.append_row(line)
    total_pipes = mainboard.get_width() * mainboard.get_height() - mainboard.count("#")

    repaired_mainboard, is_invalid = repair(mainboard.copy())
    if is_invalid:
        raise Exception("Whoot?")

    fully_repaired_mainboard = None
    candidates = [repaired_mainboard]
    while candidates:
        candidate = min(candidates, key=lambda s: s.count("."))
        candidates.remove(candidate)

        if candidate.count(".") == 0:
            fully_repaired_mainboard = candidate
            break

        for x, y in candidate.iter():
            if candidate[x, y] == ".":
                possible_pipes = get_possible_pipes(candidate, x, y)
                if not possible_pipes:
                    continue
                for possible_pipe in possible_pipes:
                    new_candidate = candidate.copy()
                    new_candidate[x, y] = possible_pipe
                    new_candidate, is_invalid = repair(new_candidate)
                    if is_invalid:
                        continue
                    if is_inner_circle(new_candidate, x, y, total_pipes):
                        continue
                    candidates.append(new_candidate)

    return get_print_time(repaired_mainboard), get_print_time(fully_repaired_mainboard)


def guess_and_repair(mainboard):
    pass


def repair(mainboard):
    has_repaired_tile = True
    while has_repaired_tile:
        has_repaired_tile = False
        for x, y in mainboard.iter():
            if mainboard[x, y] == ".":
                was_repaired, is_invalid = check_tile(mainboard, x, y)
                if is_invalid:
                    return None, True
                if was_repaired:
                    has_repaired_tile = True

    return mainboard, False


def check_tile(mainboard, x, y):
    fixed_connections = [
        mainboard[x - 1, y] in ["F", "L", "-"],
        mainboard[x + 1, y] in ["7", "J", "-"],
        mainboard[x, y - 1] in ["F", "7", "|"],
        mainboard[x, y + 1] in ["L", "J", "|"],
    ]

    free_connections = [
        mainboard[x - 1, y] == ".",
        mainboard[x + 1, y] == ".",
        mainboard[x, y - 1] == ".",
        mainboard[x, y + 1] == ".",
    ]

    if sum(fixed_connections) > 2:
        return False, True
    elif sum(fixed_connections) == 2:
        mainboard[x, y] = get_pipe(fixed_connections)
        return True, False
    elif sum(fixed_connections) == 1 and sum(free_connections) == 1:
        combined = [x or y for x, y in zip(fixed_connections, free_connections)]
        mainboard[x, y] = get_pipe(combined)
        return True, False
    elif sum(fixed_connections) == 0 and sum(free_connections) == 2:
        mainboard[x, y] = get_pipe(free_connections)
        return True, False
    elif sum(fixed_connections) + sum(free_connections) < 2:
        return False, True

    return False, False


def get_pipe(connections):
    if connections[0] and connections[1]:
        return "-"
    elif connections[0] and connections[2]:
        return "J"
    elif connections[0] and connections[3]:
        return "7"
    elif connections[1] and connections[2]:
        return "L"
    elif connections[1] and connections[3]:
        return "F"
    elif connections[2] and connections[3]:
        return "|"
    else:
        raise Exception("Whoot?")


def get_possible_pipes(mainboard, x, y):
    fixed_connections = [
        mainboard[x - 1, y] in ["F", "L", "-"],
        mainboard[x + 1, y] in ["7", "J", "-"],
        mainboard[x, y - 1] in ["F", "7", "|"],
        mainboard[x, y + 1] in ["L", "J", "|"],
    ]

    if sum(fixed_connections) != 1:
        return None

    free_connections = [
        mainboard[x - 1, y] == ".",
        mainboard[x + 1, y] == ".",
        mainboard[x, y - 1] == ".",
        mainboard[x, y + 1] == ".",
    ]

    if fixed_connections[0]:
        possible_pipes = [None, "-", "J", "7"]
    elif fixed_connections[1]:
        possible_pipes = ["-", None, "L", "F"]
    elif fixed_connections[2]:
        possible_pipes = ["J", "L", None, "|"]
    elif fixed_connections[3]:
        possible_pipes = ["7", "F", "|", None]
    else:
        raise Exception("Whoot?")

    return [possible_pipes[i] for i in range(len(possible_pipes)) if free_connections[i]]


def is_inner_circle(mainboard, x, y, total_pipes):
    out = 1 if mainboard[x, y] in ["F", "L", "-"] else 2 if mainboard[x, y] in ["J", "|"] else 3
    start = tuple([x, y, out])

    path = []
    curr = start
    while start not in path:
        x, y, out = curr
        if out == 0:
            xn = x - 1
            yn = y
        elif out == 1:
            xn = x + 1
            yn = y
        elif out == 2:
            xn = x
            yn = y - 1
        elif out == 3:
            xn = x
            yn = y + 1
        else:
            raise Exception("Whoot?")

        next_pipe = mainboard[xn, yn]
        if next_pipe == ".":
            return False
        elif next_pipe == "|":
            outn = 3 if out == 3 else 2
        elif next_pipe == "-":
            outn = 0 if out == 0 else 1
        elif next_pipe == "7":
            outn = 3 if out == 1 else 0
        elif next_pipe == "F":
            outn = 3 if out == 0 else 1
        elif next_pipe == "J":
            outn = 2 if out == 1 else 0
        elif next_pipe == "L":
            outn = 2 if out == 0 else 1
        else:
            raise Exception("Whoot?")

        curr = tuple([xn, yn, outn])
        path.append(curr)

    return len(path) < total_pipes


def get_print_time(mainboard):
    base_print_times = {
        "|": 2,
        "-": 3,
        "F": 5,
        "7": 7,
        "L": 11,
        "J": 13,
    }

    print_time = 0
    for x, y in mainboard.iter():
        if mainboard[x, y] in base_print_times:
            print_time += base_print_times[mainboard[x, y]] * (1 + x * 1000 + y)
    return print_time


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
