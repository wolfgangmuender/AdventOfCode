import os
import time
from collections import defaultdict
from copy import deepcopy

TEST_SOLUTION1 = tuple([10185, 13797])
TEST_SOLUTION2 = tuple([10614, 13707])


def solve(puzzle_input):
    exact_locations = {}
    relative_locations = defaultdict(list)
    relative_locations_same = defaultdict(list)
    shifted_locations = defaultdict(dict)
    for line in puzzle_input:
        location, position = line.split(" is ")
        if position.startswith("at "):
            exact_locations[location] = tuple([int(c) for c in position.replace("at ", "").split(",")])
        elif position.startswith("between "):
            between = tuple([loc for loc in sorted(position.replace("between ", "").split(" and "))])
            relative_locations[location].append(between)
            relative_locations_same[between].append(location)
        elif " from " in position:
            shift, origin = position.split(" from ")
            shifted_locations[location][origin] = tuple([int(c) for c in shift.split(",")])
        else:
            raise Exception("Whoot?")

    shifted_locations2 = deepcopy(shifted_locations)

    for between, relative_location in relative_locations.items():
        if len(relative_location) == 2:
            loc1, loc2 = relative_location[0]
            loc3, loc4 = relative_location[1]
            if loc1 == loc3:
                shifted_locations2[loc2][loc4] = tuple([0, 0])
            elif loc1 == loc4:
                shifted_locations2[loc2][loc3] = tuple([0, 0])
        elif len(relative_location) > 2:
            print(relative_location)

    for between, relative_location in relative_locations_same.items():
        if len(relative_location) == 2:
            shifted_locations2[relative_location[0]][relative_location[1]] = tuple([0,0])
        elif len(relative_location) > 2:
            raise Exception("Whoot?")


    locations = deepcopy(exact_locations)
    curr_len = 0
    while curr_len < len(locations):
        curr_len = len(locations)
        for location, shifts in shifted_locations2.items():
            for source, shift in shifts.items():
                if source in locations:
                    locations[location] = tuple([locations[source][0] + shift[0], locations[source][1] + shift[1]])
                elif location in locations:
                    locations[source] = tuple([locations[location][0] - shift[0], locations[location][1] - shift[1]])

        for location, relative_location in relative_locations.items():
            for sources in relative_location:
                if sources[0] in locations and sources[1] in locations:
                    rel1 = locations[sources[0]]
                    rel2 = locations[sources[1]]
                    locations[location] = tuple([int((rel1[0] + rel2[0]) / 2), int((rel1[1] + rel2[1]) / 2)])
                elif location in locations and sources[0] in locations:
                    rel1 = locations[location]
                    rel2 = locations[sources[0]]
                    locations[sources[1]] = tuple([2 * rel1[0] - rel2[0], 2 * rel1[1] - rel2[1]])
                elif location in locations and sources[1] in locations:
                    rel1 = locations[location]
                    rel2 = locations[sources[1]]
                    locations[sources[0]] = tuple([2 * rel1[0] - rel2[0], 2 * rel1[1] - rel2[1]])

    return locations["SHOVEL"], locations["X"]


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
