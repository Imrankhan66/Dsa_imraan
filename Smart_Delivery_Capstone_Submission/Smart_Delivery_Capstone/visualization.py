"""Optional graph visualization and runtime comparison."""
import random
import time
from graph import DeliveryGraph
from shortest_path import dijkstra

def show_network(graph, route=None):
    try:
        import matplotlib.pyplot as plt
        import networkx as nx
    except ImportError:
        print("Visualization needs optional packages. Run: pip install -r requirements.txt")
        return

    network = nx.Graph()
    for source, edges in graph.adjacency.items():
        for destination, distance in edges:
            network.add_edge(source, destination, weight=distance)

    positions = nx.spring_layout(network, seed=12)
    plt.figure(figsize=(9, 6))
    nx.draw_networkx(network, positions, node_color="#dbeafe",
                     edge_color="#64748b", node_size=1400, font_size=9)
    edge_labels = nx.get_edge_attributes(network, "weight")
    nx.draw_networkx_edge_labels(network, positions, edge_labels=edge_labels)
    if route and len(route) > 1:
        route_edges = list(zip(route, route[1:]))
        nx.draw_networkx_edges(network, positions, edgelist=route_edges,
                               edge_color="#e53935", width=3.5)
    plt.title("Smart Delivery Route Network")
    plt.axis("off")
    plt.tight_layout()
    output = "outputs/delivery_network.png"
    plt.savefig(output, dpi=160)
    plt.show()
    print(f"Network image saved to {output}")

def run_benchmark():
    random.seed(21)
    print("\nDIJKSTRA PERFORMANCE BENCHMARK")
    print("Locations | Roads | Runtime (ms) | Shortest distance")
    for size in (10, 30, 60, 100):
        graph = DeliveryGraph()
        for i in range(size):
            graph.add_location(f"P{i}")
        # Chain edges guarantee that a path exists.
        for i in range(size - 1):
            graph.add_road(f"P{i}", f"P{i+1}", random.randint(1, 15))
        # Add extra roads to create alternate routes.
        for _ in range(size):
            a, b = random.sample(range(size), 2)
            graph.add_road(f"P{a}", f"P{b}", random.randint(1, 15))
        start = time.perf_counter()
        distance, _ = dijkstra(graph, "P0", f"P{size-1}")
        elapsed = (time.perf_counter() - start) * 1000
        print(f"{size:9} | {graph.road_count():5} | {elapsed:12.4f} | {distance:g} km")
    print("Runtime is machine-dependent; run more than once for a fair comparison.")
