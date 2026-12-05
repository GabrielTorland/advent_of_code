INSTRUCTIONS = ['r', 'o', 'y', 'g', 'b', 'v']


def get_barcodes(inputPath="./input.txt"):
    return [line.strip() for line in open(inputPath).readlines()]

def is_valid_instructions(purposal, barcode):
    n = len(purposal)
    determined = {}
    for i in range(len(barcode)):
        j = i % n
        p = determined[j] if j in determined else purposal[j]
        b =  barcode[i] 

        if (p == '?' and b != '?'):
            determined[j] = b

        if p == '?' or b == '?' or p == b: continue
        return False
    return True

def get_minimum_number_of_instructions(barcode):
    n = len(barcode)

    for i in range(1, n + 1):
        purposal = barcode[:i]

        if is_valid_instructions(purposal, barcode):
            return i


if __name__ == "__main__":
    barcodes = get_barcodes()
    instructions = 0
    for barcode in barcodes:
        instructions += get_minimum_number_of_instructions(barcode)
        print(instructions)

    print("Part 1: ", instructions)
