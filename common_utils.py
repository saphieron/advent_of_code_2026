
def count_elements(input: list):
    element_counts = dict()
    for id in input:
        if not id in element_counts:
            element_counts[id] = 1
        else:
            element_counts[id] += 1
    return element_counts

def count_elements_and_sort(input: list, should_give_most_elements: bool):
    element_counts = count_elements(input)
    items = sorted(element_counts.items(),
                   key=lambda item: item[1], reverse=should_give_most_elements)
    return items
