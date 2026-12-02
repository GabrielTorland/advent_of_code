from collections import defaultdict

INSTRUCTION_MAP = { "r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
INSTRUCTIONS_LENGTH = len(INSTRUCTION_MAP)

def get_program(inputFile="./input.txt"):
    program = []
    for instruction in open(inputFile).read().strip():
        program.append(INSTRUCTION_MAP[instruction])

    return program, INSTRUCTION_MAP.values()

# the longest path is always instruction to instruction
# the longest path between different instruction is always instructions length - 1 unless some instructions are missing in the program
# since one were missing, I had to subtract one
# I also added the instruction lenght since we start from red and go to red in my input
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
