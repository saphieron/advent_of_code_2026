import pickle
import math

TEST_PART1_INPUT1 = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""

TEST_PART1_RESULT1 = "6"


class Graph():
    top_right: Vertex
    top_left: Vertex
    bottom_left: Vertex
    bottom_right: Vertex

    def __init__(self, graph_width: int):
        self.top_right = None
        self.top_left = None
        self.bottom_left = None
        self.bottom_right = None
        w, h = graph_width, graph_width
        array2d = [[Vertex("", []) for x in range(w)] for y in range(h)]
        self.graph_in_array = array2d


class Vertex():
    edge_up: str
    edge_right: str
    edge_down: str
    edge_left: str

    def __init__(self, vertex_id, edges):
        self.vertex_id = vertex_id
        self.unordered_edges = edges
        self.edge_up = ""
        self.edge_right = ""
        self.edge_down = ""
        self.edge_left = ""

    def string_representation(self) -> str:
        return f"<vertex: id:{self.vertex_id},e:{self.unordered_edges},u:{self.edge_up}>"

    def __str__(self):
        return self.string_representation()

    def __repr__(self):
        return self.string_representation()


def traverse_graph_for_ordering(graph: dict[str][list[str]]):
    square_height = int(math.sqrt(len(graph.keys())))
    print()
    ordered_graph = Graph(int(math.sqrt(len(graph.keys()))))
    corners = []
    for key in graph:
        if len(graph[key]) == 2:
            vertex = Vertex(key, graph[key])
            corners.append(vertex)

    print(len(ordered_graph.graph_in_array))
    print(f"corners: {corners}")

    ordered_graph.top_left = corners[0]
    ordered_graph.graph_in_array[0][0] = ordered_graph.top_left
    next_vertex_id = ordered_graph.top_left.unordered_edges[0]
    ordered_graph.top_left.unordered_edges = ordered_graph.top_left.unordered_edges[1:]
    for i in range(1, square_height):
        next_vertex = Vertex(next_vertex_id, graph[next_vertex_id])
        next_vertex.unordered_edges.remove(
            ordered_graph.graph_in_array[i-1][0].vertex_id)
        next_vertex.edge_left = ordered_graph.graph_in_array[i-1][0].vertex_id

        ordered_graph.graph_in_array[i][0] = next_vertex
        ordered_graph.graph_in_array[i-1][0].edge_right = next_vertex_id

        for id_from_edges in next_vertex.unordered_edges:
            if len(graph[id_from_edges]) < 4:
                next_vertex_id = id_from_edges
                break

        # TODO: find of the remaining two edges the one that itself only has 3 edges or 2 edges

    for i in range(0, square_height):
        print(ordered_graph.graph_in_array[i][0], end="")


def print_graph_formatted(graph: dict[str][list[str]]):
    for key in graph:
        edges_to = graph[key]
        print(key + " -> " + ','.join(edges_to))


MAX_VALUE = math.inf


def reconstruct_path_from_distances(source, destination, distances, previous_vertices) -> list[str]:
    if previous_vertices[source][destination] == None:
        return []
    path = [destination]
    dest_temp = destination
    while source != dest_temp:
        dest_temp = previous_vertices[source][dest_temp]
        path.insert(0, dest_temp)
    return path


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


def floyd_warshall_algorithm(graph: dict[str][list[str]]):
    distances = {}
    previous_vertices = {}
    for key_x in graph:
        distances[key_x] = {}
        previous_vertices[key_x] = {}
        for key_y in graph:
            distances[key_x][key_y] = MAX_VALUE
            previous_vertices[key_x][key_y] = None

    # all the distances between the direct neighbours:
    for key in graph:
        distances[key][key] = 0  # distance to self is obv 0
        previous_vertices[key][key] = key
        # distance to direct neighbours is just 1
        for neighbour in graph[key]:
            distances[key][neighbour] = 1
            distances[neighbour][key] = 1
            previous_vertices[key][neighbour] = key
            previous_vertices[neighbour][key] = neighbour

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
                    previous_vertices[i][j] = previous_vertices[k][j]
        print("|")
    return (distances, previous_vertices)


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


def find_graph_center(instructions: list[str]):
    graph = assemble_graph(instructions)
    distances, previous_vertices = floyd_warshall_algorithm(graph)
    center = find_center_from_distances(graph, distances)

    with open('input_data/distances.pickle', 'wb') as file:
        pickle.dump(distances, file)

    with open('input_data/previous_vertices.pickle', 'wb') as file:
        pickle.dump(previous_vertices, file)

    with open('input_data/graph.pickle', 'wb') as file:
        pickle.dump(graph, file)

    with open('input_data/center.pickle', 'wb') as file:
        pickle.dump(center, file)

    return (center, previous_vertices)


def run_tests_part1(testname, input, expected):
    actual = find_graph_center(input)
    assert expected == actual, f"Expected {expected}, actual {actual}"
    print(f"{testname} - Expected {expected}, actual {actual}")


def part2(graph, distances, previous_vertices, center):
    # print_graph_formatted(graph)
    # print(distances)
    # print(previous_vertices)
    # print(center)

    path_center_to_1 = reconstruct_path_from_distances(
        center, "1", distances, previous_vertices)
    print(path_center_to_1)
    path_center_to_2 = reconstruct_path_from_distances(
        center, "2", distances, previous_vertices)
    print(path_center_to_2)
    path_center_to_3 = reconstruct_path_from_distances(
        center, "3", distances, previous_vertices)
    print(path_center_to_3)


if __name__ == '__main__':
    print("Part 1\n")
    # run_tests_part1("Test 1", TEST_PART1_INPUT1.split(
    #     "\n"), TEST_PART1_RESULT1)

    # instruction_lines = []
    # with open("input_data/day6_input.txt", "r") as f:
    #     for line in f:
    #         instruction_lines.append(line.strip('\n'))
    # center, previous_vertices = find_graph_center(instruction_lines)
    # print(f"Day 5, part 1 result {center}")

    distances = {}
    previous_vertices = {}
    graph = {}
    center = ""
    with open('input_data/distances.pickle', 'rb') as file:
        serialized_data = file.read()
        file.seek(0)
        distances = pickle.load(file)

    with open('input_data/previous_vertices.pickle', 'rb') as file:
        serialized_data = file.read()
        file.seek(0)
        previous_vertices = pickle.load(file)

    with open('input_data/graph.pickle', 'rb') as file:
        serialized_data = file.read()
        file.seek(0)
        graph = pickle.load(file)

    with open('input_data/center.pickle', 'rb') as file:
        serialized_data = file.read()
        file.seek(0)
        center = pickle.load(file)

    # part2(graph, distances, previous_vertices, center)

    traverse_graph_for_ordering(graph)
