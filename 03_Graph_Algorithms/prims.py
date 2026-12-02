
import heapq

from dijkstra import graph1, graph2

def prims_algorithm(graph, start):

    visited = {start}
    priority_queue = []

    mst_edges = []
    total_cost = 0

    for neighbour, weight in graph[start].items():

        heapq.heappush(
            priority_queue,
            (weight, start, neighbour)
        )

    while priority_queue and len(visited) < len(graph):

        weight, current, neighbour = (
            heapq.heappop(priority_queue)
        )

        if neighbour in visited:
            continue

        visited.add(neighbour)

        mst_edges.append(
            (current, neighbour, weight)
        )

        total_cost += weight

        for next_vertex, next_weight in graph[neighbour].items():

            if next_vertex not in visited:

                heapq.heappush(
                    priority_queue,
                    (
                        next_weight,
                        neighbour,
                        next_vertex
                    )
                )

    return mst_edges, total_cost

def display_mst(graph, start, name):

    edges, total = prims_algorithm(graph, start)

    print("\n" + "=" * 50)
    print(name)
    print("MINIMUM SPANNING TREE")
    print("=" * 50)

    for source, destination, weight in edges:

        print(
            f"{source} -- {destination} "
            f"(Weight: {weight})"
        )

    print("\nTotal MST cost:", total)

def main():

    display_mst(graph1, "A", "GRAPH 1 - FIGURE 1")

    display_mst(graph2, "A", "GRAPH 2 - FIGURE 2")

if __name__ == "__main__":
    main()