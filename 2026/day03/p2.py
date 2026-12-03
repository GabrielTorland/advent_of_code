from itertools import combinations
from collections import defaultdict

class Line:
    def __init__(self, p1, p2):
        self.p1 = p1
        self.p2 = p2

    def distance(self):
        return abs(self.p2[0] - self.p1[0]) + abs(self.p2[1] - self.p1[1])

    @staticmethod
    def slope(p1, p2):
        dividend = p2[0] - p1[0]
        divisor = p2[1] - p1[1]
        if divisor == 0: return 0

        return dividend / divisor

    @staticmethod
    def distance_between(p1, p2):
        return abs(p2[0] - p1[0]) + abs(p2[1] - p1[1])

    def is_parallel(self, other):
        slope =  Line.slope(self.p1, self.p2)
        other_slope = Line.slope(other.p1, other.p2)

        if slope == 0 and other_slope == 0:

            if (self.p2[0] - self.p1[0]) == 0:
                return other.p2[0] - other.p1[0] == 0
            else:
                return other.p2[1] - other.p1[1] == 0

        return slope == other_slope


    def is_a_square(self, other):
        distance = self.distance()
        other_distance = other.distance()
        if distance != other_distance:
            return False

        if Line.slope(self.p1, other.p1) == Line.slope(self.p2, other.p2) and Line.distance_between(self.p1, other.p1) == distance and Line.distance_between(self.p2, other.p2) == distance and Line.distance_between(self.p1, other.p2) == Line.distance_between(self.p2, other.p1):
            return True
        elif Line.slope(self.p1, other.p2) == Line.slope(self.p2, other.p1) and Line.distance_between(self.p1, other.p2) == distance and Line.distance_between(self.p2, other.p1) == distance and Line.distance_between(self.p1, other.p1) == Line.distance_between(self.p2, other.p2):
            return True
        else:
            return False

         


class Square:
    def __init__(self, p1, p2, p3, p4):
        self.points = frozenset((p1, p2, p3, p4))

    def __hash__(self):
        return hash(self.points)
    def __eq__(self, other):
        return len(self.points.difference(other.points)) == 0
    def __ne__(self, other):
        return not self.__eq__(other)

def draw_squares(squares, input_path="./input.txt", output_path="./output.txt"):
    with open(input_path) as f:
        base_grid = [list(line.rstrip("\n")) for line in f]

    with open(output_path, "w") as out:
        for idx, square in enumerate(squares, start=1):
            grid = [row[:] for row in base_grid]

            for r, c in square.points:
                grid[r][c] = "O"

            out.write(f"Square {idx}: {sorted(square.points)}\n")
            for row in grid:
                out.write("".join(row) + "\n")
            out.write("\n")


def get_tree_lines(input_path="./input.txt"):
    points = [] 
    for i, line in enumerate(open(input_path).readlines()):
        for j, c in enumerate(line):
            if c != "#": continue
            points.append((i, j))

    lines = defaultdict(list)
    for i, p1 in enumerate(points):
        for p2 in points[i+1:]:
            lines[Line.slope(p1, p2)].append(Line(p1, p2))


    return lines 

def get_squares(tree_lines):
    squares = set()
    for lines in tree_lines.values():
        for i, line in enumerate(lines):
            for other_line in lines[i+1:]:
                if not line.is_a_square(other_line): continue
                
                square = Square(line.p1, line.p2, other_line.p1, other_line.p2)
                if square not in squares:
                    squares.add(square)

    draw_squares(squares)
    print(len(squares))


if __name__ == "__main__":
    tree_lines = get_tree_lines()
    get_squares(tree_lines)

