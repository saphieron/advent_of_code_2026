import math

TEST_PART1_INPUT1 = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""

TEST_PART1_RESULT1 = "6"


def print_graph_formatted(graph: dict[str][list[str]]):
    for key in graph:
        edges_to = graph[key]
        print(key + " -> " + ','.join(edges_to))


MAX_VALUE = math.inf


def find_center_from_distances(graph: dict[str][list[str]], distances: dict[str, dict[str, int]]) -> str:
    maximum = 0
    vertex_in_center = 0
    vertices_list = []
    for key in graph.keys():
        vertices_list.append(key)
    minimum = MAX_VALUE
    for i in vertices_list:
        max_for_vertex = 0
        for j in vertices_list:
            if distances[i][j] > max_for_vertex and distances[i][j] != MAX_VALUE:
                max_for_vertex = distances[i][j]
        if max_for_vertex < minimum:
            vertex_in_center = i
            minimum = max_for_vertex
    print(f"{maximum} - {vertex_in_center}")
    return str(vertex_in_center)


def floyd_warshall_algorithm(graph: dict[str][list[str]]) -> dict[str, dict[str, int]]:
    distances = {}
    for key_x in graph:
        distances[key_x] = {}
        for key_y in graph:
            distances[key_x][key_y] = MAX_VALUE

    number_of_vertices = len(graph.keys())
    # all the distances between the direct neighbours:
    for key in graph:
        distances[key][key] = 0  # distance to self is obv 0
        # distance to direct neighbours is just 1
        for neighbour in graph[key]:
            distances[key][neighbour] = 1
            distances[neighbour][key] = 1

    vertices_list = []
    for key in graph.keys():
        vertices_list.append(key)
    vertices_list = sorted(vertices_list)
    count = 0
    for k in vertices_list:
        print("-", end="")
        for i in vertices_list:
            count += 1
            if count % 100 == 0:
                print(".", end="", flush=True)
            for j in vertices_list:
                if distances[i][j] > distances[i][k] + distances[k][j]:
                    distances[i][j] = distances[i][k] + distances[k][j]
        print("|")
    return distances


def assemble_graph(instruction_manual_lines: list[str]) -> dict[str][list[str]]:
    graph = {}
    for line in instruction_manual_lines:
        if line == "\n":
            continue
        parts = line.split("-")
        vertex_source = parts[0]
        edges_to = parts[1].split(",")
        if not vertex_source in graph:
            graph[vertex_source] = []
        for vertex_target in edges_to:
            graph[vertex_source].append(vertex_target)
            if not vertex_target in graph:
                graph[vertex_target] = []
            graph[vertex_target].append(vertex_source)

    return graph


def find_graph_center(instructions: list[str]) -> str:
    graph = assemble_graph(instructions)
    distances = floyd_warshall_algorithm(graph)
    return find_center_from_distances(graph, distances)


def run_tests_part1(testname, input, expected):
    actual = find_graph_center(input)
    assert expected == actual, f"Expected {expected}, actual {actual}"
    print(f"{testname} - Expected {expected}, actual {actual}")


if __name__ == '__main__':
    print("Part 1\n")
    run_tests_part1("Test 1", TEST_PART1_INPUT1.split(
        "\n"), TEST_PART1_RESULT1)

    instruction_lines = []
    with open("input_data/day6_input.txt", "r") as f:
        for line in f:
            instruction_lines.append(line.strip('\n'))
    result = find_graph_center(instruction_lines)
    print(f"Day 5, part 1 result {result}")
