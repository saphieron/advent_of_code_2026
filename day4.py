TEST_PART1_INPUT1 = "rgbrgbrgbr"
TEST_PART1_RESULT1 = 3

TEST_PART1_INPUT2 = "?rv"
TEST_PART1_RESULT2 = 2

TEST_PART1_INPUT3 = "o??v???y"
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

TEST_PART1_INPUT10 = "o???b?g"
#   oggob
TEST_PART1_RESULT10 = 5
# orr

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


def find_fitting_replacement_for_lost_command(barcode_line: str, sequence: BarcodeSequence, current_programming: str, pos_in_barcode_line: int) -> list[str]:
    # command_with_most_occurences_at_pos = VALID_COMMANDS[0]
    # most_occurences = 0
    occurences_per_command_type = dict()

    for command in VALID_COMMANDS:
        occurences = 0
        for suffix_length in range(0, sequence.end-pos_in_barcode_line):
            i = 1
            command_pos = sequence.start + len(current_programming)
            while (command_pos < len(barcode_line)):
                if barcode_line[command_pos] == command:
                    occurences += 1
                command_pos = sequence.start + len(current_programming) + \
                    (len(current_programming)+1+suffix_length)*i
                i += 1
        occurences_per_command_type[command] = occurences

    valid_occurences = sorted(occurences_per_command_type.items(),
                              key=lambda item: item[1], reverse=True)

    valid_commands = [valid_occurences[0][0]]
    highest_score = valid_occurences[0][1]
    if len(valid_occurences) > 1:
        for pair in valid_occurences[1:]:
            if highest_score == pair[1]:
                if pair[1] == 0:
                    break
                valid_commands.append(pair[0])
            else:
                break

        # if occurences > most_occurences:
        #     command_with_most_occurences_at_pos = command

    return valid_commands


def find_shortest_programming_for_sequence(barcode_line: str, sequence: BarcodeSequence, current_programming: str) -> str:
    # def find_shortest_programming_for_sequence(barcode_line: str, sequence: BarcodeSequence) -> str:
    if sequence.start < 0:
        return VALID_COMMANDS[0]  # Any command single letter command will do
    if sequence.start == sequence.end:
        return barcode_line[sequence.start]

    # current_programming = barcode_line[sequence.start]
    if check_if_programming_covers_sequence(barcode_line, sequence, current_programming):
        return current_programming
    for pos_in_barcode_line in range(sequence.start+1, sequence.end+1):

        if check_if_programming_covers_sequence(barcode_line, sequence, current_programming):
            break

        if barcode_line[pos_in_barcode_line] != LOST_COMMAND:
            current_programming += barcode_line[pos_in_barcode_line]
            continue

        # command_with_most_occurences_at_pos = find_fitting_replacement_for_lost_command(
        #     barcode_line, sequence, current_programming, pos_in_barcode_line)
        command_candidates = find_fitting_replacement_for_lost_command(
            barcode_line, sequence, current_programming, pos_in_barcode_line)
        if len(command_candidates) == 1:
            current_programming += command_candidates[0]
            continue
        else:
            shortest_programming = len(barcode_line)
            best_programming = ""
            for candidate in command_candidates:
                programming = find_shortest_programming_for_sequence(
                    barcode_line, sequence, current_programming+candidate)
                if len(programming) < shortest_programming:
                    best_programming = programming
            current_programming = best_programming

    rest = sequence.start % len(current_programming)
    if rest > 0:
        chars_to_prepend = current_programming[-rest:]
        current_programming = chars_to_prepend + \
            current_programming[:-rest]

    return current_programming


def find_barcode_programming_length(broken_barcode_lines: list[str]) -> int:
    sum = 0
    for barcode_line in broken_barcode_lines:
        sequence = find_sequence(barcode_line)
        programming = find_shortest_programming_for_sequence(
            barcode_line, sequence, barcode_line[sequence.start])
        print(
            f"barcode line {barcode_line}, found programming {programming}, prog length {len(programming)}")
        sum += len(programming)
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

    # run_tests_part1("Test summed up", [TEST_PART1_INPUT1, TEST_PART1_INPUT2,
    #                 TEST_PART1_INPUT3, TEST_PART1_INPUT4, TEST_PART1_INPUT5, TEST_PART1_INPUT6],
    #                 sum([TEST_PART1_RESULT1, TEST_PART1_RESULT2, TEST_PART1_RESULT3, TEST_PART1_RESULT4, TEST_PART1_RESULT5, TEST_PART1_RESULT6]))

    # run_tests_part1("Test reddit 1", [
    #                 "?rr", "???ro?o", "???rr?", "??b?bb", "b?o?y??y"], sum([1, 2, 1, 1, 3]))

    # barcodes = []
    # with open("input_data/day4_input.txt", "r") as f:
    #     for line in f:
    #         barcodes.append(line.strip('\n'))
    # result = find_barcode_programming_length(barcodes)
    # print(f"Day 4, part 1 result {result}")
