from itertools import combinations

def get_tree_map(input_path="./input.txt"):
    tree_map = {}
    lines = open(input_path).readlines()
    for i, line in enumerate(lines):
        tree_map[i] = set(j for j, c in enumerate(line) if c == "#")

    return tree_map, len(lines), len(lines[0].strip())

def get_squares(tree_map):
    rows = sorted(tree_map.keys())
    squares = set()
    for i in rows:
        for j in rows[i+1:]:
            common = tree_map[i].intersection(tree_map[j])
            cols = list(combinations(common, 2))
            for col in cols:
                if abs(col[0] - col[1]) != (j - i):
                    continue

                squares.add((i, j, col[0], col[1]))

    return squares



if __name__ == "__main__":
    tree_map, rows, cols = get_tree_map()
    print("Part 1: ", len(get_squares(tree_map)))

