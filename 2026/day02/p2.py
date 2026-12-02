from collections import defaultdict

INSTRUCTION_MAP = { "r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
INSTRUCTIONS_LENGTH = len(INSTRUCTION_MAP)

def get_program(inputFile="./input.txt"):
    program = []
    for instruction in open(inputFile).read().strip():
        program.append(INSTRUCTION_MAP[instruction])

    return program, INSTRUCTION_MAP.values()

def find_longest_program(program):
    instructions = defaultdict(int)
    for instruction in program:
        instructions[instruction] += 1

    total_distance = (len(instructions.keys()) - 1) * (INSTRUCTIONS_LENGTH - 1) + INSTRUCTIONS_LENGTH - 1 
    for count in instructions.values():
        total_distance += (count-1) * INSTRUCTIONS_LENGTH

    return total_distance


if __name__ == "__main__":
    program, _ =  get_program()

    print("Part 2: ", find_longest_program(program))
