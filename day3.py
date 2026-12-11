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


def find_second_tree_corner(forest_as_list, pos_i, pos_j):
    for i in range(pos_i+1, len(forest_as_list[pos_j])):
        if forest_as_list[pos_j][i] == '#':
            return i-pos_i
    return 0


def check_for_tree_square_at(forest_as_list, pos_i, pos_j) -> bool:
    if forest_as_list[pos_j][pos_i] != '#':
        return False
    second_tree_distance = find_second_tree_corner(
        forest_as_list, pos_i, pos_j)
    if second_tree_distance == 0:
        return False

    found_third_tree = False
    found_fourth_tree = False
    if pos_j+second_tree_distance < len(forest_as_list):
        found_third_tree = forest_as_list[pos_j +
                                          second_tree_distance][pos_i] == "#"
    if pos_j+second_tree_distance < len(forest_as_list) and pos_i+second_tree_distance < len(forest_as_list[pos_j]):
        found_fourth_tree = forest_as_list[pos_j +
                                           second_tree_distance][+second_tree_distance] == "#"
    if found_third_tree and found_fourth_tree:
        return True
    return False


def count_squares_in_forest(input_forest) -> int:
    forest_as_list = input_forest.split("\n")
    amount_squares_found = 0
    for j in range(0, len(forest_as_list)):
        for i in range(0, len(forest_as_list[j])):
            if check_for_tree_square_at(forest_as_list, i, j):
                amount_squares_found += 1
    return amount_squares_found


def run_tests_part1(testname, input_forest, expected):
    actual = count_squares_in_forest(input_forest)
    assert expected == actual, f"Expected {expected}, actual {actual}"
    print(f"{testname} - Expected {expected}, actual {actual}")


if __name__ == '__main__':
    run_tests_part1("Test input 1", TEST_PART1_INPUT1, TEST_PART1_RESULT1)
    run_tests_part1("Test input 2", TEST_PART1_INPUT2, TEST_PART1_RESULT2)
    # run_tests_part1("Test input 3", TEST_PART1_INPUT3, TEST_PART1_RESULT3)
    # run_tests_part1("Test input 3", TEST_PART1_INPUT3, TEST_PART1_RESULT4)
