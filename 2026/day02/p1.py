
INSTRUCTION_MAP = { "r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
INSTRUCTIONS_LENGTH = len(INSTRUCTION_MAP)

def get_program(inputFile="./input.txt"):
    program = []
    for instruction in open(inputFile).read().strip():
        program.append(INSTRUCTION_MAP[instruction])

    return program, INSTRUCTION_MAP.values()

def run(program):
    current_position = 0
    total_distance = 0
    for instruction in program:
        next_position = instruction

        distance = 0
        if next_position == current_position:
            distance = INSTRUCTIONS_LENGTH
        else:
            distance = (next_position - current_position) % INSTRUCTIONS_LENGTH

        total_distance += distance
        current_position = next_position
    return total_distance




if __name__ == "__main__":
    program, instruction_set =  get_program()

    print("Part 1: ", run(program))
