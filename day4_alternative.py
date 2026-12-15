
TEST_PART1_INPUT1 = "rgbrgbrgbr"
TEST_PART1_RESULT1 = 3

TEST_PART1_INPUT2 = "?rv"
TEST_PART1_RESULT2 = 2

TEST_PART1_INPUT3 = "o??v???y"  # ovyvo
TEST_PART1_RESULT3 = 5

TEST_PART1_INPUT4 = "???"
TEST_PART1_RESULT4 = 1

TEST_PART1_INPUT5 = "??b?????"
TEST_PART1_RESULT5 = 1

TEST_PART1_INPUT6 = "??bg?v??"
TEST_PART1_RESULT6 = 4

TEST_PART1_INPUT7 = "rrrrrrrb"
TEST_PART1_RESULT7 = 8

TEST_PART1_INPUT8 = "b?gbv?b?g"
TEST_PART1_RESULT8 = 3

TEST_PART1_INPUT9 = "??yvo???"
TEST_PART1_RESULT9 = 3

# TEST_PART1_INPUT10 = "?rg??r??"
# TEST_PART1_RESULT10 = 2

# TEST_PART1_INPUT10 = "o???b?g"
#   oggob
# TEST_PART1_RESULT10 = 5
TEST_PART1_INPUT10 = "yrrorrrrrrrrrrrrrrrrrrrrrrrrrrrrr?"
TEST_PART1_RESULT10 = 33

TEST_PART1_INPUT11 = "rorov"
TEST_PART1_RESULT11 = 5

TEST_PART1_INPUT12 = "r?b??ooy"  # rrbrrooy
TEST_PART1_RESULT12 = 8

TEST_PART1_INPUT13 = "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"
TEST_PART1_RESULT13 = 16

VALID_COMMANDS = "roygbv"
VALID_COMMANDS_LIST = ["r", "o", "y", "g", "b", "v"]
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


def find_barcode_programming_length(barcodes: list[str]) -> int:
    sum = 0
    for barcode in barcodes:
        for sequence_length in range(1, len(barcode)+1):
            found_sequence = True
            pattern_found = {}
            for pos_in_barcode, color in enumerate(barcode):
                if color == LOST_COMMAND:
                    continue
                pos_in_pattern = pos_in_barcode % sequence_length

                if pos_in_pattern in pattern_found:
                    if pattern_found[pos_in_pattern] != color:
                        found_sequence = False
                        break
                else:
                    pattern_found[pos_in_pattern] = color
            if found_sequence:
                sum += sequence_length
                break
    return sum


def run_tests_part1(testname, input, expected):
    actual = find_barcode_programming_length(input)
    assert expected == actual, f"Expected {expected}, actual {actual}"
    print(f"{testname} - Expected {expected}, actual {actual}")


if __name__ == '__main__':
    print("Part 1\n")

    run_tests_part1("Test input 1", [TEST_PART1_INPUT1], TEST_PART1_RESULT1)
    run_tests_part1("Test input 2", [TEST_PART1_INPUT2], TEST_PART1_RESULT2)
    run_tests_part1("Test input 3", [TEST_PART1_INPUT3], TEST_PART1_RESULT3)
    run_tests_part1("Test input 4", [TEST_PART1_INPUT4], TEST_PART1_RESULT4)
    run_tests_part1("Test input 5", [TEST_PART1_INPUT5], TEST_PART1_RESULT5)
    run_tests_part1("Test input 6", [TEST_PART1_INPUT6], TEST_PART1_RESULT6)
    run_tests_part1("Test input 7", [TEST_PART1_INPUT7], TEST_PART1_RESULT7)
    run_tests_part1("Test input 8", [TEST_PART1_INPUT8], TEST_PART1_RESULT8)
    run_tests_part1("Test input 9", [TEST_PART1_INPUT9], TEST_PART1_RESULT9)
    run_tests_part1("Test input 10", [TEST_PART1_INPUT10], TEST_PART1_RESULT10)
    run_tests_part1("Test input 11", [TEST_PART1_INPUT11], TEST_PART1_RESULT11)
    run_tests_part1("Test input 12", [TEST_PART1_INPUT12], TEST_PART1_RESULT12)

    run_tests_part1("Test summed up", [TEST_PART1_INPUT1, TEST_PART1_INPUT2,
                    TEST_PART1_INPUT3, TEST_PART1_INPUT4, TEST_PART1_INPUT5, TEST_PART1_INPUT6],
                    sum([TEST_PART1_RESULT1, TEST_PART1_RESULT2, TEST_PART1_RESULT3, TEST_PART1_RESULT4, TEST_PART1_RESULT5, TEST_PART1_RESULT6]))

    run_tests_part1("Test reddit 1", [
                    "?rr", "???ro?o", "???rr?", "??b?bb", "b?o?y??y"], sum([1, 2, 1, 1, 3]))

    barcodes = []
    with open("input_data/day4_input.txt", "r") as f:
        for line in f:
            barcodes.append(line.strip('\n'))
    result = find_barcode_programming_length(barcodes)
    print(f"Day 4, part 1 result {result}")
    assert 8144 == result, f"Expected {8144}, actual {result}"

    print("Part 2\n")
    barcode = "".join(barcodes)
    result = find_barcode_programming_length([barcode])
    print(f"Day 4, part 2 result {result}")
