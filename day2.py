from common_utils import count_elements

ROBOT_ROUTE = "roygbv"

TEST1_INPUT = "roygbv"
TEST1_RESULT = 11
TEST2_INPUT = "vbgyor"
TEST2_RESULT = 30
TEST3_INPUT = "vvvvvv"
TEST3_RESULT = 35

# distance_lookup = {'r':{'r':}}

def count_stop_occurrences(robot_programming):
    result = count_elements(list(robot_programming))
    print(result)
    return result

def maximise_distance_for_programming(robot_programming):
    count_stop_occurrences(robot_programming)
    distance = 0
    for current_pos in range(0, len(ROBOT_ROUTE)):
        print("TODO continue here")
        exit(1)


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


def run_tests(testname, input, expected):
    actual = traverse_program(input)
    assert expected == actual, f"Expected {expected}, actual {actual}"
    print(f"{testname} - Expected {expected}, actual {actual}")


if __name__ == '__main__':
    run_tests("Test input 1", TEST1_INPUT, TEST1_RESULT)
    run_tests("Test input 2", TEST2_INPUT, TEST2_RESULT)
    run_tests("Test input 3", TEST3_INPUT, TEST3_RESULT)

    with open("input_data/day2_input.txt") as f:
        robot_program = f.readline().strip('\n')
        result = traverse_program(robot_program)
        print(f"Day 2 result {result}")

    maximise_distance_for_programming(TEST1_INPUT)