import sys
import math
from enum import Enum

def to_str(value):
    if value == 0:
        return ""
    return str(value)

def to_int(value):
    if value == "":
        return 0
    return int(value)

class Operation(Enum):
    ADD = 0
    MULTIPLY = 1
    DIVIDE = 2
    REPLACE = 3
    OCTAL = 4
    BKSP = 5

class Button:
    def __init__(self, text):
        self.text = text
        strip_text = text.strip("[]")
        if strip_text[0] == "*":
            self.op = Operation.MULTIPLY
            self.value = int(strip_text[1:])
        elif strip_text[0] == "/":
            self.op = Operation.DIVIDE
            self.value = int(strip_text[1:])
        elif strip_text == "oct":
            self.op = Operation.OCTAL
        elif strip_text == "bksp":
            self.op = Operation.BKSP
        elif len(strip_text.split("->")) == 2:
            conv_values = strip_text.split("->")
            self.op = Operation.REPLACE
            self.value = conv_values[0]
            self.to_value = conv_values[1]
        else:
            self.op = Operation.ADD
            self.value = int(strip_text)
    
    def press(self, value: int) -> int:
        match self.op:
            case Operation.ADD:
                return to_int(to_str(value) + str(self.value))
            case Operation.MULTIPLY:
                return value * self.value
            case Operation.DIVIDE:
                return math.floor(value / self.value)
            case Operation.REPLACE:
                str_value = str(value).replace(self.value, self.to_value)
                if str_value == "":
                    return 0
                return to_int(str_value)
            case Operation.OCTAL:
                return int(format(value, "o"))
            case Operation.BKSP:
                str_value = to_str(value)
                if len(str_value) > 0:
                    return to_int(str_value[:len(str_value)-1])
                return 0

def part1(buttons: list[Button]):
    number_set = set()
    for b in buttons:
        number_set.add(b.press(0))
    has_new_numbers = True
    while has_new_numbers:
        new_number_set = number_set.copy()
        for value in number_set:
            for b in buttons:
                press_value = b.press(value)
                if len(str(press_value)) > 4:
                    continue
                new_number_set.add(press_value)
        if len(new_number_set) == len(number_set):
            has_new_numbers = False
        number_set = new_number_set
    return sum(number_set)

if len(sys.argv) < 2:
    raise IndexError("filename is a required argument")
filename = sys.argv[1]
fp = open(filename, 'r')
buttons = [Button(l) for l in fp.read().split(' ')]
print(part1(buttons))
