import csv
import math


def count_elements_and_sort(input: list, should_give_most_elements: bool):
    element_counts = dict()
    for id in input:
        if not id in element_counts:
            element_counts[id] = 1
        else:
            element_counts[id] += 1
    items = sorted(element_counts.items(),
                   key=lambda item: item[1], reverse=should_give_most_elements)
    return items


def find_three_largest_in_list(input: list, should_give_most_elements: bool):
    items = count_elements_and_sort(input, should_give_most_elements)

    result = []
    for i in range(0, min(3, len(items))):
        result.append(items[i][0])
    print(result)
    return result


def day_1_part_1(input: list, should_give_most_elements: bool):
    three_largest = find_three_largest_in_list(
        input, should_give_most_elements)
    product = math.prod(three_largest)
    print(product)
    return product


def read_in_csv(filename):
    elements = []
    with open(filename) as csvfile:
        myreader = csv.reader(csvfile)
        for row in myreader:
            elements.append(int(row[0]))
    return elements


if __name__ == '__main__':
    give_most_elements = True
    day1_testinput = [57, 57, 55, 57, 76, 78, 57, 45, 43,
                      78, 43, 76, 43, 78, 57, 45, 57, 76, 43, 43, 76]
    result = day_1_part_1(day1_testinput, give_most_elements)
    expected = 186276
    print(
        f"Test - Three most common IDs are: expected: {expected}, actual {result}\n")
    assert (expected == result)

    input_data_day1 = "input_data/day1_input.csv"
    day1_input = read_in_csv(input_data_day1)
    result = day_1_part_1(day1_input, give_most_elements)
    print(f"Three most common IDs are: {result}\n")

    give_least_elements = False
    result = day_1_part_1(day1_input, give_least_elements)
    print(f"Three least common IDs are: {result}")
