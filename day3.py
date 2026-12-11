TEST_PART1_INPUT1 = """#...#
.....
.....
.....
#...#"""
TEST_PART1_RESULT1 = 1

TEST_PART1_INPUT2 = """#.#.#
.....
#.#.#
.....
#.#.#"""
TEST_PART1_RESULT2 = 5

TEST_PART1_INPUT3 = """.##..
.##.#
.....
#.##.
..##."""
TEST_PART1_RESULT3 = 2

TEST_PART1_INPUT4 = """#...#..
.......
..#...#
.......
#...#..
.......
..#...#"""
TEST_PART1_RESULT4 = 2

TEST_PART1_INPUT5 = """#####
#####
#####
#####
#####"""
TEST_PART1_RESULT5 = 30

TEST_PART1_INPUT6 = """#.###
.##.#
##.##
.#.#.
.##.#"""
TEST_PART1_RESULT6 = 1


def find_second_tree_corner(forest_as_list, pos_i, pos_j):
    corners_found = []
    for i in range(pos_i+1, len(forest_as_list[pos_j])):
        if forest_as_list[pos_j][i] == '#':
            corners_found.append(i-pos_i)
    return corners_found


def third_and_fourth_corners_for_distances(forest_as_list, pos_i, pos_j, second_tree_distances):
    valid_squares = 0
    for distance in second_tree_distances:
        found_third_tree = False
        found_fourth_tree = False
        if pos_j+distance < len(forest_as_list):
            found_third_tree = forest_as_list[pos_j +
                                              distance][pos_i] == "#"
        if pos_j+distance < len(forest_as_list) and pos_i+distance < len(forest_as_list[pos_j]):
            found_fourth_tree = forest_as_list[pos_j +
                                               distance][pos_i+distance] == "#"
        if found_third_tree and found_fourth_tree:
            valid_squares += 1
    return valid_squares


def check_for_tree_square_at(forest_as_list, pos_i, pos_j) -> int:
    squares_found = 0
    if forest_as_list[pos_j][pos_i] != '#':
        return squares_found
    second_tree_distances = find_second_tree_corner(
        forest_as_list, pos_i, pos_j)
    if len(second_tree_distances) == 0:
        return squares_found

    return third_and_fourth_corners_for_distances(forest_as_list, pos_i, pos_j, second_tree_distances)


def count_squares_in_forest(forest_as_list) -> int:
    amount_squares_found = 0
    for j in range(0, len(forest_as_list)):
        for i in range(0, len(forest_as_list[j])):
            amount_squares_found += check_for_tree_square_at(
                forest_as_list, i, j)
    return amount_squares_found


def run_tests_part1(testname, input_forest, expected):
    forest_as_list = input_forest.split("\n")
    actual = count_squares_in_forest(forest_as_list)
    assert expected == actual, f"Expected {expected}, actual {actual}"
    print(f"{testname} - Expected {expected}, actual {actual}")


if __name__ == '__main__':
    run_tests_part1("Test input 1", TEST_PART1_INPUT1, TEST_PART1_RESULT1)
    run_tests_part1("Test input 2", TEST_PART1_INPUT2, TEST_PART1_RESULT2)
    run_tests_part1("Test input 3", TEST_PART1_INPUT3, TEST_PART1_RESULT3)
    run_tests_part1("Test input 4", TEST_PART1_INPUT4, TEST_PART1_RESULT4)
    run_tests_part1("Test input 5", TEST_PART1_INPUT5, TEST_PART1_RESULT5)
    run_tests_part1("Test input 6", TEST_PART1_INPUT6, TEST_PART1_RESULT6)

    input_forest = ""
    with open("input_data/day3_input.txt") as file:
        input_forest = [line.rstrip() for line in file]

    result = count_squares_in_forest(input_forest)
    print(f"Day 3, part 1 result {result}")
