FILE = "input.txt"


def read_file(file_input):
    with open(file_input, 'r') as file:
        lines = file.readlines()
    for x, line in enumerate(lines):
        lines[x] = line.strip('\n')
    return lines


def puzzle_one(puzzle):
    for x, number in enumerate(puzzle):
        puzzle[x] = int(number)
    occurrences = dict()
    for number in puzzle:
        if number not in occurrences:
            occurrences[number] = 1
        else:
            occurrences[number] += 1
    first, second, third, last, nd_last, rd_last = [0, 0], [0, 0], [0, 0], [0, float('inf')], [0, float('inf')], [0,
                                                                                                                  float(
                                                                                                                      'inf')]
    for key in occurrences:
        if occurrences[key] > first[1]:
            third = second.copy()
            second = first.copy()
            first[0] = key
            first[1] = occurrences[key]
        elif occurrences[key] > second[1]:
            third = second.copy()
            second[0] = key
            second[1] = occurrences[key]
        elif occurrences[key] > third[1]:
            third[0] = key
            third[1] = occurrences[key]

        if occurrences[key] < last[1]:
            rd_last = nd_last.copy()
            nd_last = last.copy()
            last[0] = key
            last[1] = occurrences[key]
        elif occurrences[key] < nd_last[1]:
            rd_last = nd_last.copy()
            nd_last[0] = key
            nd_last[1] = occurrences[key]
        elif occurrences[key] < rd_last[1]:
            rd_last[0] = key
            rd_last[1] = occurrences[key]
    return first, second, third, last, nd_last, rd_last


if __name__ == '__main__':
    puzzle_input = read_file(FILE)
    puzzle_one_output = puzzle_one(puzzle_input)
    print("Puzzle 1.1: ", puzzle_one_output[0][0] * puzzle_one_output[1][0] * puzzle_one_output[2][0])
    print("Puzzle 1.2: ", puzzle_one_output[3][0] * puzzle_one_output[4][0] * puzzle_one_output[5][0])
