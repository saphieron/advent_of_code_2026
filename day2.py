from common_utils import count_elements

ROBOT_ROUTE = "roygbv"

PART1_TEST1_INPUT = "roygbv"
PART1_TEST1_RESULT = 11
PART1_TEST2_INPUT = "vbgyor"
PART1_TEST2_RESULT = 30
PART1_TEST3_INPUT = "vvvvvv"
PART1_TEST3_RESULT = 35

PART2_TEST1_INPUT = "vrvbvg"
PART2_TEST1_RESULT = 33
PART2_TEST2_INPUT = "groovyyoyo"
PART2_TEST2_RESULT = 55
PART2_TEST3_INPUT = "roygbvroygbvroygbv"
PART2_TEST3_RESULT = 103

MAXIMUM_DISTANCE_SEQUENCE = "rvbgyo"
MAX_STEP_TO_NEXT = 5


def count_stop_occurrences(robot_programming):
    result = count_elements(list(robot_programming))
    return result


def maximise_distance_for_programming(robot_programming):
    occurrences = count_stop_occurrences(robot_programming)
    distance = 0
    step_to_next = MAX_STEP_TO_NEXT
    for next_max_pos in MAXIMUM_DISTANCE_SEQUENCE:
        if next_max_pos in occurrences:
            if next_max_pos != MAXIMUM_DISTANCE_SEQUENCE[0]:
                distance += (occurrences[next_max_pos]-1) * 6
                distance += step_to_next
                step_to_next = MAX_STEP_TO_NEXT
            else:
                distance += (occurrences[next_max_pos]) * 6
        else:
            step_to_next -= 1

    return distance


def traverse_program(robot_programming) -> int:
    distance = 0
    current_pos = 0
    for next_stop in robot_programming:
        if next_stop == ROBOT_ROUTE[current_pos]:
            distance += 6
            continue
        not_found = True
        while not_found:
            if ROBOT_ROUTE[current_pos] != next_stop:
                distance += 1
                current_pos += 1
                if current_pos >= len(ROBOT_ROUTE):
                    current_pos = 0
                continue
            else:
                break
    return distance


def run_tests_part1(testname, input, expected):
    actual = traverse_program(input)
    assert expected == actual, f"Expected {expected}, actual {actual}"
    print(f"{testname} - Expected {expected}, actual {actual}")


def run_tests_part2(testname, input, expected):
    actual = maximise_distance_for_programming(input)
    assert expected == actual, f"Expected {expected}, actual {actual}"
    print(f"{testname} - Expected {expected}, actual {actual}")


if __name__ == '__main__':
    print("Part 1\n")
    run_tests_part1("Test input 1", PART1_TEST1_INPUT, PART1_TEST1_RESULT)
    run_tests_part1("Test input 2", PART1_TEST2_INPUT, PART1_TEST2_RESULT)
    run_tests_part1("Test input 3", PART1_TEST3_INPUT, PART1_TEST3_RESULT)
    robot_program = ""
    with open("input_data/day2_input.txt") as f:
        robot_program = f.readline().strip('\n')

    result = traverse_program(robot_program)
    print(f"Day 2, part 1 result {result}")

    print("Part 2\n")

    run_tests_part2("Test input 1", PART2_TEST1_INPUT, PART2_TEST1_RESULT)
    run_tests_part2("Test input 2", PART2_TEST2_INPUT, PART2_TEST2_RESULT)
    run_tests_part2("Test input 3", PART2_TEST3_INPUT, PART2_TEST3_RESULT)

    result = maximise_distance_for_programming(robot_program)
    print(f"Day 2, part 2 result {result}")
