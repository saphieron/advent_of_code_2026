import copy
import re


TEST_PART1_INPUT1 = "[9] [*9] [/2] [1->9] [oct] [bksp]"

OP_SIMPLE_NUM = "NUM"
OP_MULT = "*"
OP_DIV = "/"
OP_BKSP = "BKSP"
OP_OCT = "OCT"
OP_REPLACE = "->"


class ButtonOperation:
    def __init__(self, type, val_a: int = 0, val_b: int = 0):
        self.val_type = type
        self.val_a = val_a
        self.val_b = val_b
        if self.val_type == OP_DIV and self.val_a == 0:
            raise Exception("Cannot use DIV with value 0")

    def string_representation(self) -> str:
        if self.val_type == OP_BKSP or self.val_type == OP_OCT:
            return f"<{self.val_type}>"
        if self.val_type == OP_SIMPLE_NUM or self.val_type == OP_MULT or self.val_type == OP_DIV:
            return f"<{self.val_type},{self.val_a}>"
        return f"<{self.val_type},{self.val_a},{self.val_b}>"

    def __str__(self):
        return self.string_representation()

    def __repr__(self):
        return self.string_representation()

    def perform_operation(self, input: int) -> int:
        if self.val_type == OP_SIMPLE_NUM:
            if input == 0:
                return self.val_a
            return int(str(input) + str(self.val_a))

        if self.val_type == OP_MULT:
            return input * self.val_a

        if self.val_type == OP_DIV:
            return input // self.val_a

        if self.val_type == OP_BKSP:
            if input == 0 or input < 10:
                return 0
            return int(str(input)[:-1])

        if self.val_type == OP_OCT:
            # return int(str(input), base=8)
            return int(oct(input)[2:])

        if self.val_type == OP_REPLACE:
            return int(str(input).replace(str(self.val_a), str(self.val_b)))

# TESTED AND WORKED
# assert ButtonOperation(OP_SIMPLE_NUM, 3).perform_operation(0) == 3
# assert ButtonOperation(OP_SIMPLE_NUM, 3).perform_operation(5) == 53
# assert ButtonOperation(OP_MULT, 2).perform_operation(0) == 0
# assert ButtonOperation(OP_MULT, 2).perform_operation(5) == 10
# # assert ButtonOperation(OP_DIV, 0).perform_operation(0) == 0 # tested manually, worked
# assert ButtonOperation(OP_DIV, 2).perform_operation(0) == 0
# assert ButtonOperation(OP_DIV, 2).perform_operation(10) == 5
# assert ButtonOperation(OP_BKSP).perform_operation(10) == 1
# assert ButtonOperation(OP_BKSP).perform_operation(1) == 0
# assert ButtonOperation(OP_BKSP).perform_operation(0) == 0
# assert ButtonOperation(OP_OCT).perform_operation(0) == 0
# assert ButtonOperation(OP_OCT).perform_operation(1) == 1
# assert ButtonOperation(OP_OCT).perform_operation(20) == 24
# assert ButtonOperation(OP_REPLACE, 4, 1).perform_operation(441) == 111
# assert ButtonOperation(OP_REPLACE, 4, 1).perform_operation(333) == 333
# assert ButtonOperation(OP_REPLACE, 4, 1).perform_operation(0) == 0
# assert ButtonOperation(OP_REPLACE, 4, 1).perform_operation(423) == 123


PATTERN_SIMPLE_NUM = r"\[[0-9]\]"
PATTERN_BACKSPACE = r"\[bksp\]"
PATTERN_OCT = r"\[oct\]"
PATTERN_MULT = r"\[\*[0-9]\]"
PATTERN_DIV = r"\[\/[0-9]\]"
PATTERN_REPLACE = r"\[[0-9]->[0-9]\]"


def parse_buttons(input: str):
    pattern_simple_num = re.compile(PATTERN_SIMPLE_NUM)
    pattern_backspace = re.compile(PATTERN_BACKSPACE)
    pattern_oct = re.compile(PATTERN_OCT)
    pattern_mult = re.compile(PATTERN_MULT)
    pattern_div = re.compile(PATTERN_DIV)
    pattern_replace = re.compile(PATTERN_REPLACE)

    buttons = input.split(" ")
    starter_ops = []
    other_ops = []

    for button in buttons:
        if pattern_simple_num.search(button) != None:
            starter_ops.append(ButtonOperation(OP_SIMPLE_NUM, int(button[1])))
            continue
        if pattern_backspace.search(button) != None:
            other_ops.append(ButtonOperation(OP_BKSP))
            continue
        if pattern_oct.search(button) != None:
            other_ops.append(ButtonOperation(OP_OCT))
            continue
        if pattern_mult.search(button) != None:
            op = ButtonOperation(OP_MULT, int(button[2]))
            other_ops.append(op)
            continue
        if pattern_div.search(button) != None:
            op = ButtonOperation(OP_DIV, int(button[2]))
            other_ops.append(op)
            continue
        if pattern_replace.search(button) != None:
            op = ButtonOperation(OP_REPLACE, int(button[1]), int(button[4]))
            if op.val_a == 0:
                starter_ops.append(op)
            else:
                other_ops.append(op)
            continue

    return starter_ops, other_ops


def sum_of_all_variants_part1(input: str) -> int:
    starter_ops, other_ops = parse_buttons(input)
    result = {}
    all_operations = starter_ops + other_ops
    depth = 1
    chains = []
    for start_op in starter_ops:
        chains.append([start_op])
        for second_lvl_op in all_operations:
            chains.append([start_op, second_lvl_op])
            for third_lvl_op in all_operations:
                chains.append([start_op, second_lvl_op, third_lvl_op])

    sum = 0
    for chain in chains:
        value = 0
        for op in chain:
            value = op.perform_operation(value)
        if not value in result:
            result[value] = chain
            sum += value

    # for key in result:
    #     print(f"{key}, {result[key]}")

    print(sum)
    return sum


def sum_of_all_variants_part2(input: str) -> int:
    sum = 0
    starter_ops, other_ops = parse_buttons(input)
    all_operations = starter_ops + other_ops
    results = {}
    start_value = 0
    for start_op in starter_ops:
        op_value = start_op.perform_operation(start_value)
        if not start_value in results:
            results[op_value] = [start_op]
            sum += op_value
    still_some_change = True
    while still_some_change:
        still_some_change = False
        keys_of_this_round = list(results.keys())
        for key in keys_of_this_round:
            for op in all_operations:
                next_value = op.perform_operation(key)
                if len(str(next_value)) > 4:
                    # print(
                    #     f"{next_value} too long, with op {results[key]} + {op}")
                    continue
                if not next_value in results:
                    previous_ops = results[key]
                    second_round = copy.deepcopy(previous_ops)
                    second_round.append(op)
                    results[next_value] = second_round
                    still_some_change = True
                    # print(f"added {next_value}, with op {second_round}")
                    sum += next_value
    return sum


def run_tests_part1(testname, input, expected):
    actual = sum_of_all_variants_part1(input)
    assert expected == actual, f"Expected {expected}, actual {actual}"
    print(f"{testname} - Expected {expected}, actual {actual}")


def run_tests_part2(testname, input, expected):
    actual = sum_of_all_variants_part2(input)
    assert expected == actual, f"Expected {expected}, actual {actual}"
    print(f"{testname} - Expected {expected}, actual {actual}")


if __name__ == '__main__':
    print("Part 1\n")

    run_tests_part1("Test input 1", TEST_PART1_INPUT1, 4268)

    available_buttons = ""
    with open("input_data/day5_input.txt", "r") as f:
        for line in f:
            available_buttons = line.strip('\n')
    result = sum_of_all_variants_part1(available_buttons)
    print(f"Day 5, part 1 result {result}")

    print("Part 2\n")
    run_tests_part2("Test input 1", TEST_PART1_INPUT1, 35332647)

    result = sum_of_all_variants_part2(available_buttons)
    print(f"Day 5, part 2 result {result}")
