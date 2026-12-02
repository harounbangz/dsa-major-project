
import heapq

# GRAPH 1: Assignment Figure 1
graph1 = {
    "A": {"D": 4},
    "B": {"D": 8, "C": 2},
    "C": {"B": 2, "E": 5, "J": 10},
    "D": {
        "A": 4, "B": 8, "F": 6,
        "G": 3, "H": 9, "K": 6
    },
    "E": {"C": 5, "H": 4, "I": 9, "J": 2},
    "F": {"D": 6, "G": 1, "K": 7},
    "G": {"D": 3, "F": 1, "K": 4},
    "H": {"D": 9, "E": 4, "I": 3, "K": 6},
    "I": {"E": 9, "H": 3, "J": 7},
    "J": {"C": 10, "E": 2, "I": 7, "L": 1},
    "K": {"D": 6, "F": 7, "G": 4, "H": 6},
    "L": {"J": 1}
}

# GRAPH 2: Assignment Figure 2
graph2 = {
    "A": {"B": 2, "D": 15, "I": 9},
    "B": {"A": 2, "C": 3, "D": 5, "E": 17},
    "C": {"B": 3, "E": 12, "F": 18},
    "D": {"A": 15, "B": 5, "E": 4, "G": 6},
    "E": {
        "B": 17, "C": 12, "D": 4,
        "F": 13, "G": 11, "H": 7
    },
    "F": {"C": 18, "E": 13, "H": 14},
    "G": {"D": 6, "E": 11, "H": 19, "I": 8, "J": 1},
    "H": {"E": 7, "F": 14, "G": 19, "J": 16},
    "I": {"A": 9, "G": 8, "J": 1},
    "J": {"G": 1, "H": 16, "I": 1}
}

# Dijkstra's Algorithm
def dijkstra(graph, start):

    distances = {
        vertex: float("inf")
        for vertex in graph
    }

    previous = {
        vertex: None
        for vertex in graph
    }

    distances[start] = 0

    priority_queue = [(0, start)]

    while priority_queue:

        current_distance, current_vertex = (
            heapq.heappop(priority_queue)
        )

        if current_distance > distances[current_vertex]:
            continue

        for neighbour, weight in graph[current_vertex].items():

            new_distance = current_distance + weight

            if new_distance < distances[neighbour]:

                distances[neighbour] = new_distance
                previous[neighbour] = current_vertex

                heapq.heappush(
                    priority_queue,
                    (new_distance, neighbour)
                )

    return distances, previous

# Reconstruct shortest path
def get_path(previous, start, destination):

    path = []
    current = destination

    while current is not None:

        path.append(current)
        current = previous[current]

    path.reverse()

    if path[0] != start:
        return None

    return path

# Display shortest distances
def display_distances(graph, start):

    distances, previous = dijkstra(graph, start)

    print(f"\nShortest distances from {start}:")

    for vertex in graph:

        path = get_path(previous, start, vertex)

        print(
            f"{start} -> {vertex}: "
            f"Cost = {distances[vertex]}, "
            f"Path = {' -> '.join(path)}"
        )

# Generate adjacency matrix
def display_adjacency_matrix(graph):

    vertices = list(graph.keys())

    print("\nADJACENCY MATRIX")

    print("   ", end="")

    for vertex in vertices:
        print(f"{vertex:>5}", end="")

    print()

    for row in vertices:

        print(f"{row:>3}", end="")

        for column in vertices:

            if column in graph[row]:
                value = graph[row][column]
            else:
                value = 0

            print(f"{value:>5}", end="")

        print()

# Main program
def main():

    print("=" * 60)
    print("       DIJKSTRA GRAPH ALGORITHM")
    print("=" * 60)

    print("\nGRAPH 1 - FIGURE 1")

    display_adjacency_matrix(graph1)
    display_distances(graph1, "A")

    distances, previous = dijkstra(graph1, "A")

    path = get_path(previous, "A", "L")

    print("\nSHORTEST PATH FROM A TO L")
    print("Path:", " -> ".join(path))
    print("Total cost:", distances["L"])

    print("\n" + "=" * 60)
    print("GRAPH 2 - FIGURE 2")

    display_adjacency_matrix(graph2)
    display_distances(graph2, "A")

    print("\nGRAPH ANALYSIS COMPLETED")
    print("=" * 60)

if __name__ == "__main__":
    main()