FILE = "input.txt"

letter_code = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}


def read_file(file_input):
    with open(file_input, 'r') as file:
        lines = file.readlines()
    for x, line in enumerate(lines):
        lines[x] = line.strip('\n')
    return lines[0]


def day2part1(input_line):
    position = 0
    sum_of_movement = 0
    for letter in input_line:
        distance = (letter_code[letter] - position) % 6
        if distance == 0:
            sum_of_movement += 6
        else:
            sum_of_movement += distance
        position = letter_code[letter]
    return sum_of_movement


def day2part2(input_line):
    amount_per_letter = {'o': 0, 'y': 0, 'g': 0, 'b': 0, 'v': 0, 'r': 0}
    position = 0
    sum_of_movement = 0
    for letter in input_line:
        amount_per_letter[letter] += 1
    for key, value in amount_per_letter.items().__reversed__():
        if value == 0:
            continue
        if key != 'r':
            sum_of_movement += (letter_code[key] - position) % 6
            position = (position - 1) % 6
            sum_of_movement += (value - 1) * 6
        else:
            sum_of_movement += value * 6
    return sum_of_movement


if __name__ == '__main__':
    puzzle_input = read_file(FILE)
    print(day2part1(puzzle_input))
    print(day2part2(puzzle_input))
