import math

def find_three_largest_in_list(input):
    return [0,1,2]

def day_1(input):
    three_largest = find_three_largest_in_list(input)
    print(three_largest)
    
    return math.prod(three_largest)


if __name__ == '__main__':
    inputlist_day_1 = [57, 57, 55, 57, 76, 78, 57, 45, 43,
                       78, 43, 76, 43, 78, 57, 45, 57, 76, 43, 43, 76]
    result = day_1(inputlist_day_1)
    print(result)
