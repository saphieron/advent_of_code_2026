TEST_PART1_INPUT1 = "rgbrgbrgbr"
TEST_PART1_RESULT1 = 3
# TEST_PART1_SEQUENCE1 = "rgb"

TEST_PART1_INPUT2 = "?rv"
TEST_PART1_RESULT2 = 2
# TEST_PART1_SEQUENCE2 = "vr"

TEST_PART1_INPUT3 = "o??v???y"
TEST_PART1_RESULT3 = 5
# TEST_PART1_SEQUENCE3 = "ovyvo"

TEST_PART1_INPUT4 = "???"
TEST_PART1_RESULT4 = 1
# TEST_PART1_SEQUENCE4 = "r"

TEST_PART1_INPUT5 = "??b?????"
TEST_PART1_RESULT5 = 1


# from enum import Enum

# class State(Enum):
#     NO_SEQUENCE_ENCOUNTERED = 1
#     SEQUENCE_ENCOUNTERED = 2

VALID_COMMANDS = "roygbv"
LOST_COMMAND = "?"


class BarcodeSequence:
    def __init__(self, start_point, end_point):
        self.start = start_point
        self.end = end_point

    def length(self) -> int:
        return self.end-self.start


def find_sequence(barcode_line: str):
    found_sequence = False
    sequence_start_pos = -1
    sequence_end_pos = -1
    for i in range(0, len(barcode_line)):
        if not found_sequence:
            if barcode_line[i] != LOST_COMMAND:
                found_sequence = True
                sequence_start_pos = i
            else:
                continue
        else:
            if barcode_line[i] != LOST_COMMAND:
                sequence_end_pos = i

    return BarcodeSequence(sequence_start_pos, sequence_end_pos)


def check_if_programming_covers_sequence(barcode_line: str, sequence: BarcodeSequence, current_programming: str) -> bool:
    step_in_programming = 0
    for i in range(sequence.start, sequence.end+1):
        if barcode_line[i] == current_programming[step_in_programming] or barcode_line[i] == LOST_COMMAND:
            step_in_programming += 1
            if step_in_programming >= len(current_programming):
                step_in_programming = 0
            continue
        else:
            return False
    return True


def find_fitting_replacement_for_lost_command(barcode_line: str, sequence: BarcodeSequence, current_programming: str, pos_in_barcode_line: int) -> str:
    command_with_most_occurences_at_pos = VALID_COMMANDS[0]
    most_occurences = 0
    for command in VALID_COMMANDS:
        occurences = 0
        for stepping_distance in range(1, sequence.end-pos_in_barcode_line):
            for j in range(pos_in_barcode_line, sequence.end, len(current_programming)+stepping_distance):
                # occurences = 0
                print(f"barcode_line[j] {barcode_line[j]}, at j{j}")
                if barcode_line[j] == command:
                    occurences += 1
        if occurences > most_occurences:
            command_with_most_occurences_at_pos = command

    return command_with_most_occurences_at_pos


def find_shortest_programming_for_sequence(barcode_line: str, sequence: BarcodeSequence) -> str:
    if sequence.start < 0:
        return VALID_COMMANDS[0]  # Any command single letter command will do
    if sequence.start == sequence.end:
        return barcode_line[sequence.start]

    current_programming = barcode_line[sequence.start]
    if check_if_programming_covers_sequence(barcode_line, sequence, current_programming):
        return current_programming
    for pos_in_barcode_line in range(sequence.start+1, sequence.end+1):
        # current_programming+=barcode_line[i]
        if check_if_programming_covers_sequence(barcode_line, sequence, current_programming):
            return current_programming

        if barcode_line[pos_in_barcode_line] != LOST_COMMAND:
            current_programming += barcode_line[pos_in_barcode_line]
            continue

        command_with_most_occurences_at_pos = find_fitting_replacement_for_lost_command(
            barcode_line, sequence, current_programming, pos_in_barcode_line)

        current_programming += command_with_most_occurences_at_pos

    if len(current_programming) > sequence.start:
        for pos_in_barcode_line in range(0, len(current_programming)-sequence.start):
            char = current_programming[-1]
            current_programming = char+current_programming[:-1]

    # if not check_if_programming_covers_sequence(barcode_line, BarcodeSequence(0, len(barcode_line)-1), current_programming):
    #     print(
    #         f"The programming wasn't correct yet! barcode line: {barcode_line}, sequence {current_programming}")
    #     raise Exception("Programming found incorrect")

    return current_programming


def find_barcode_programmings(broken_barcode_lines: str) -> int:
    sum = 0
    for barcode_line in broken_barcode_lines:
        sequence = find_sequence(barcode_line)
        programming = find_shortest_programming_for_sequence(
            barcode_line, sequence)
        sum += len(programming)
    return sum


def run_tests_part1(testname, input, expected):
    actual = find_barcode_programmings(input)
    assert expected == actual, f"Expected {expected}, actual {actual}"
    print(f"{testname} - Expected {expected}, actual {actual}")


if __name__ == '__main__':
    print("Part 1\n")

    # run_tests_part1("Test input 1", [TEST_PART1_INPUT1], TEST_PART1_RESULT1)
    # run_tests_part1("Test input 2", [TEST_PART1_INPUT2], TEST_PART1_RESULT2)
    run_tests_part1("Test input 3", [TEST_PART1_INPUT3], TEST_PART1_RESULT3)
