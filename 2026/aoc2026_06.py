import os
import time
from collections import defaultdict

TEST_SOLUTION1 = "6"
TEST_SOLUTION2 = tuple([12, 22])


def solve(puzzle_input):
    connections = defaultdict(set)
    for line in puzzle_input:
        source, targets = line.split("-")
        for target in targets.split(","):
            connections[source].add(target)
            connections[target].add(source)

    distances, middle = get_distances(connections)

    return middle, get_coordinates(connections, distances)


def get_distances(connections):
    all_lights = connections.keys()
    all_distances = {}
    curr_min = None
    curr_middle = None
    for light in all_lights:
        distances = {light: 0}
        candidates = {light}
        while candidates:
            candidate = min(candidates, key=lambda x: distances[x])
            candidates.remove(candidate)
            for connection in connections[candidate]:
                if connection not in distances:
                    distances[connection] = distances[candidate] + 1
                    candidates.add(connection)

        all_distances[light] = distances
        if not curr_min or max(distances.values()) < curr_min:
            curr_min = max(distances.values())
            curr_middle = light

    return all_distances, curr_middle


def get_coordinates(connections, distances):
    all_lights = distances.keys()
    known_coordinates = get_initial_coordinates(distances)
    candidates = [n for coordinates in known_coordinates.values() for n in get_neighbours(coordinates)]
    while len(known_coordinates) < len(all_lights):
        if not candidates:
            print(len(known_coordinates))
            print(len(all_lights))
            print([n for n in all_lights if n not in known_coordinates])
            break

        candidate = candidates.pop(0)
        if candidate in known_coordinates.values():
            continue

        hits = []
        for light in all_lights:
            if light in known_coordinates:
                continue
            if check_distances(distances, known_coordinates, light, candidate):
                hits.append(light)
        if len(hits) == 1:
            known_coordinates[hits[0]] = candidate
            candidates += get_neighbours(candidate)
        elif len(hits) > 1:
            candidates.append(candidate)

    target_coordinate = "7" if len(connections) == 9 else "2026"
    return known_coordinates[target_coordinate]


def get_initial_coordinates(distances):
    if len(distances) == 9:
        return {"1": tuple([11, 20]), "2": tuple([10, 22]), "3": tuple([12, 20])}
    else:
        return {"1": tuple([47, 30]), "2": tuple([29, 59]), "3": tuple([56, 35])}


def get_neighbours(candidate):
    return [tuple([candidate[0] + dx, candidate[1] + dy]) for dx, dy in [[1, 0], [-1, 0], [0, 1], [0, -1]]]


def check_distances(distances, known_coordinates, light2check, coordinates2check):
    for light, coordinate in known_coordinates.items():
        distance = abs(coordinates2check[0] - coordinate[0]) + abs(coordinates2check[1] - coordinate[1])
        if distance != distances[light][light2check]:
            return False
    return True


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
