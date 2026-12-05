import os
import time

TEST_SOLUTION1 = 31
TEST_SOLUTION2 = 16


def solve(puzzle_input):
    barcodes = []
    for line in puzzle_input:
        barcodes.append(line)

    total_num_instructions = 0
    for barcode in barcodes:
        if len(set(barcode)) == 1:
            total_num_instructions += 1
        elif "?" in barcode and len(set(barcode)) == 2:
            total_num_instructions += 1
        else:
            total_num_instructions += get_num_instructions(barcode)

    the_barcode = "".join(barcodes)

    return total_num_instructions, get_num_instructions(the_barcode)


def get_num_instructions(barcode):
    for i in range(1, len(barcode)):
        sequence = barcode[:i]
        if fits(barcode, sequence):
            return len(sequence)

    return len(barcode)


def fits(barcode, sequence):
    for i in range (len(barcode)):
        j = i % len(sequence)
        if barcode[i] == "?":
            continue
        elif sequence[j] == "?":
            sequence = sequence[:j] + barcode[i] + sequence[j + 1:]
            continue
        elif barcode[i] == sequence[j]:
            continue
        else:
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
