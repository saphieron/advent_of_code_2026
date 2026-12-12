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
    sequence_start_pos = 0
    sequence_end_pos = 0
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


def find_shortest_programming(barcode_line, sequence):
    print("TODO continue here")
    exit(1)

def find_barcode_programming(broken_barcode_lines: str) -> str:
    for barcode_line in broken_barcode_lines:
        sequence = find_sequence(barcode_line)
    # Find the maximum sequence length of known characters


def run_tests_part1(testname, input, expected):
    actual = find_barcode_programming(input)
    assert expected == actual, f"Expected {expected}, actual {actual}"
    print(f"{testname} - Expected {expected}, actual {actual}")


if __name__ == '__main__':
    print("Part 1\n")

    run_tests_part1("Test input 1", [TEST_PART1_INPUT1], TEST_PART1_RESULT1)
    run_tests_part1("Test input 2", [TEST_PART1_INPUT2], TEST_PART1_RESULT2)
    run_tests_part1("Test input 3", [TEST_PART1_INPUT3], TEST_PART1_RESULT3)
