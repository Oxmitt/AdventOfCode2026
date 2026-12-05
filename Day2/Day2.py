
FILE = "example.txt"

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

if __name__ == '__main__':
    puzzle_input = read_file(FILE)
    print(day2part1(puzzle_input))



