from abc import abstractmethod
from itertools import product

class Button:

    @abstractmethod
    def press(self, value: int) -> int:
        pass

class AppendButton(Button):
    def __init__(self, value: int):
        self.value = value

    def press(self, value: int) -> int:
        if value == 0: return self.value

        if len(str(value*10 + self.value)) > 4:
            return value

        return value*10 + self.value

class MultiplyButton(Button):
    def __init__(self, value: int):
        self.value = value

    def press(self, value: int) -> int:
        if len(str(value*self.value)) > 4:
            return value
        return value*self.value

class DivideButton(Button):
    def __init__(self, value: int):
        self.value = value

    def press(self, value: int) -> int:
        return value//self.value

class ReplaceButton(Button):
    def __init__(self, prev_value: int, new_value: int):
        self.prev_value = prev_value
        self.new_value = new_value

    def press(self, value: int) -> int:
        tmp = str(value)
        return int(tmp.replace(str(self.prev_value), str(self.new_value)))

class OctButton(Button):
    def press(self, value: int) -> int:
        if len(format(value, 'o')) > 4: return value
        return int(format(value, 'o'))

class BackspaceButton(Button):
    def press(self, value: int) -> int:
        return value//10

def get_buttons(input_path="./input.txt"):
    buttons = []
    for operation in open(input_path).read().strip().replace('[', '').replace(']', '').split(' '):
        if len(operation) == 1:
            buttons.append(AppendButton(int(operation)))
        elif '*' in operation:
            buttons.append(MultiplyButton(int(operation[1:])))
        elif '/' in operation:
            buttons.append(DivideButton(int(operation[1:])))
        elif "->" in operation:
            values = operation.split("->")
            buttons.append(ReplaceButton(int(values[0]), int(values[1])))
        elif operation == "oct":
            buttons.append(OctButton())
        elif operation == "bksp":
            buttons.append(BackspaceButton())
        else:
            print("Something went wrong!")

    return buttons


def run(program, buttons):
    value = 0

    for i in program:
        button = buttons[i]
        value = button.press(value)

    return value

def solve_p1(buttons):
    frontier = {0}
    seen = {0}
    for _ in range(3):
        next_frontier = set()
        for val in frontier:
            for btn in buttons:
                next_frontier.add(btn.press(val))
        seen |= next_frontier
        frontier = next_frontier

    return sum(seen)

if __name__ == "__main__":
    buttons = get_buttons()
    print("Part 1: ", solve_p1(buttons))
