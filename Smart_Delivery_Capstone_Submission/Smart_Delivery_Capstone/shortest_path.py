"""Dijkstra's shortest path algorithm using Python's min-heap."""
import heapq

def dijkstra(graph, start, destination):
    if start not in graph.adjacency or destination not in graph.adjacency:
        raise ValueError("Start or destination is not in the delivery network.")

    distances = {location: float("inf") for location in graph.adjacency}
    previous = {location: None for location in graph.adjacency}
    distances[start] = 0
    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current = heapq.heappop(priority_queue)
        if current_distance != distances[current]:
            continue
        if current == destination:
            break

        for neighbor, road_distance in graph.adjacency[current]:
            new_distance = current_distance + road_distance
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current
                heapq.heappush(priority_queue, (new_distance, neighbor))

    if distances[destination] == float("inf"):
        return float("inf"), []

    route = []
    current = destination
    while current is not None:
        route.append(current)
        current = previous[current]
    route.reverse()
    return distances[destination], route
