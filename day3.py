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

is_part_1 = True

# PART 2
TEST_PART2_INPUT1 = """.#...
....#
.....
#....
...#."""
TEST_PART2_RESULT1 = 1

TEST_PART2_INPUT2 = """..#..
.....
#...#
.....
..#.."""
TEST_PART2_RESULT2 = 1

TEST_PART2_INPUT3 = """#..#..#
.......
.......
#..#..#
.......
.......
#..#..#"""
TEST_PART2_RESULT3 = 6

TEST_PART2_INPUT4 = """#.###
.##.#
##.##
.#.#.
.##.#"""

TEST_PART2_RESULT4 = 5

TEST_PART2_INPUT5 = """#######
#######
#######
#######
#######
#######
#######"""

TEST_PART2_RESULT5 = 196


class Vector:
    def __init__(self, dir_x, dir_y):
        self.dir_x = dir_x
        self.dir_y = dir_y

    def rotate_by_90_deg(self):
        return Vector(-self.dir_y, self.dir_x)


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def direction_to_other_point(self, other_point: 'Point') -> Vector:
        return Vector(other_point.x-self.x, other_point.y-self.y)

    def next_point_following_direction(self, direction: Vector) -> 'Point':
        return Point(self.x+direction.dir_x, self.y+direction.dir_y)

    def is_point_valid_coordinate(self, max_x, max_y) -> bool:
        return (self.x < max_x and self.y < max_y) and (self.x >= 0 and self.y >= 0)


def third_and_fourth_corners_for_distances(forest_as_list, origin_i, origin_j, second_tree_points: list[Point]):
    valid_squares = 0
    origin = Point(origin_i, origin_j)
    for second_point in second_tree_points:
        found_third_tree = False
        found_fourth_tree = False
        direction = origin.direction_to_other_point(second_point)
        direction = direction.rotate_by_90_deg()
        third_point = second_point.next_point_following_direction(direction)
        direction = direction.rotate_by_90_deg()
        fourth_point = third_point.next_point_following_direction(direction)

        if third_point.is_point_valid_coordinate(len(forest_as_list[origin_j]), len(forest_as_list)):
            found_third_tree = forest_as_list[third_point.y][third_point.x] == "#"
        if fourth_point.is_point_valid_coordinate(len(forest_as_list[origin_j]), len(forest_as_list)):
            found_fourth_tree = forest_as_list[fourth_point.y][fourth_point.x] == "#"

        if found_third_tree and found_fourth_tree:
            valid_squares += 1
    return valid_squares


def find_second_tree_corners(forest_as_list, origin_i, origin_j) -> list[Point]:
    corners_found = []
    for j in range(origin_j, len(forest_as_list[origin_j])):
        for i in range(origin_i+1, len(forest_as_list[origin_j])):
            if forest_as_list[j][i] == '#':
                corners_found.append(Point(i, j))
    return corners_found


def find_horizontal_tree_corners_only(forest_as_list, origin_i, origin_j) -> list[Point]:
    corners_found = []
    for i in range(origin_i+1, len(forest_as_list[origin_j])):
        if forest_as_list[origin_j][i] == '#':
            corners_found.append(Point(i, origin_j))
    return corners_found


def check_for_tree_square_at(forest_as_list, origin_i, origin_j) -> int:
    squares_found = 0
    if forest_as_list[origin_j][origin_i] != '#':
        return squares_found
    second_tree_points = []
    if is_part_1:
        second_tree_points = find_horizontal_tree_corners_only(
            forest_as_list, origin_i, origin_j)
    else:
        second_tree_points = find_second_tree_corners(
            forest_as_list, origin_i, origin_j)
    if len(second_tree_points) == 0:
        return squares_found

    return third_and_fourth_corners_for_distances(forest_as_list, origin_i, origin_j, second_tree_points)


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
    is_part_1 = True
    print("Part 1")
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
    print(f"Day 3, part 1 result {result}\n")

    print("Part 1")
    is_part_1 = False
    run_tests_part1("Test input 1", TEST_PART2_INPUT1, TEST_PART2_RESULT1)
    run_tests_part1("Test input 2", TEST_PART2_INPUT2, TEST_PART2_RESULT2)
    run_tests_part1("Test input 3", TEST_PART2_INPUT3, TEST_PART2_RESULT3)
    run_tests_part1("Test input 4", TEST_PART2_INPUT4, TEST_PART2_RESULT4)
    run_tests_part1("Test input 5", TEST_PART2_INPUT5, TEST_PART2_RESULT5)

    result = count_squares_in_forest(input_forest)
    print(f"Day 3, part 2 result {result}\n")
