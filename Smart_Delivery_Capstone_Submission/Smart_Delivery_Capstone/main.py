"""Main menu: connects graph, shortest-path, scheduling and visualization modules."""
from pathlib import Path
import csv
from graph import DeliveryGraph
from shortest_path import dijkstra
from scheduler import DeliveryScheduler, Delivery
from visualization import show_network, run_benchmark

BASE = Path(__file__).resolve().parent

def load_project_data():
    graph = DeliveryGraph()
    with (BASE / "data" / "roads.csv").open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            graph.add_road(row["source"], row["destination"], float(row["distance_km"]))
    scheduler = DeliveryScheduler()
    with (BASE / "data" / "deliveries.csv").open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            scheduler.add(Delivery(
                int(row["delivery_id"]), row["customer"], row["destination"],
                int(row["priority"]), int(row["deadline_hour"])
            ))
            graph.add_location(row["destination"])
    return graph, scheduler

def print_menu():
    print("\n" + "=" * 55)
    print("       SMART DELIVERY ROUTE OPTIMIZATION")
    print("=" * 55)
    print("1. Show delivery locations and roads")
    print("2. Find shortest route")
    print("3. Show greedy delivery schedule")
    print("4. Add a delivery request")
    print("5. Visualize delivery network")
    print("6. Run performance benchmark")
    print("7. Run validation tests")
    print("8. Exit")

def run_validation_tests():
    """Small built-in tests for normal, invalid and boundary conditions."""
    test_graph = DeliveryGraph()
    test_graph.add_road("Hub", "A", 4)
    test_graph.add_road("A", "B", 3)
    test_graph.add_road("Hub", "B", 10)
    test_graph.add_location("Isolated")
    passed = 0
    checks = []

    distance, path = dijkstra(test_graph, "Hub", "B")
    checks.append(("Shortest path alternate route", distance == 7 and path == ["Hub", "A", "B"]))
    distance, path = dijkstra(test_graph, "A", "A")
    checks.append(("Boundary: same start and end", distance == 0 and path == ["A"]))
    distance, path = dijkstra(test_graph, "Hub", "Isolated")
    checks.append(("Disconnected locations", distance == float("inf") and path == []))
    try:
        dijkstra(test_graph, "Missing", "A")
        checks.append(("Invalid: unknown location", False))
    except ValueError:
        checks.append(("Invalid: unknown location", True))
    try:
        test_graph.add_road("A", "B", -5)
        checks.append(("Invalid: negative road distance", False))
    except ValueError:
        checks.append(("Invalid: negative road distance", True))
    try:
        Delivery(999, "Test", "A", 0, 12)
        checks.append(("Invalid: priority below range", False))
    except ValueError:
        checks.append(("Invalid: priority below range", True))

    print("\nVALIDATION RESULTS")
    for name, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'} - {name}")
        passed += int(ok)
    print(f"\n{passed}/{len(checks)} checks passed.")
    return passed == len(checks)

def main():
    graph, scheduler = load_project_data()
    last_route = None

    while True:
        print_menu()
        choice = input("Select option (1-8): ").strip()
        try:
            if choice == "1":
                graph.display()
            elif choice == "2":
                start = input("Start location: ").strip()
                end = input("Destination: ").strip()
                distance, route = dijkstra(graph, start, end)
                if not route:
                    print("No route exists between these locations.")
                else:
                    last_route = route
                    print("Shortest route:", " -> ".join(route))
                    print(f"Total distance: {distance:g} km")
            elif choice == "3":
                print("\nGREEDY DELIVERY SCHEDULE")
                print("ID | Priority | Deadline | Customer | Destination")
                for item in scheduler.schedule():
                    print(f"{item.delivery_id} | {item.priority} | {item.deadline}:00"
                          f" | {item.customer} | {item.destination}")
                print("Rule: priority 1 is most urgent; earlier deadline breaks ties.")
            elif choice == "4":
                delivery_id = int(input("Delivery ID: "))
                customer = input("Customer name: ").strip()
                destination = input("Destination location: ").strip()
                priority = int(input("Priority (1 urgent to 5 low): "))
                deadline = int(input("Deadline hour (0-23): "))
                graph.add_location(destination)
                scheduler.add(Delivery(delivery_id, customer, destination, priority, deadline))
                print("Delivery request added.")
            elif choice == "5":
                show_network(graph, last_route)
            elif choice == "6":
                run_benchmark()
            elif choice == "7":
                run_validation_tests()
            elif choice == "8":
                print("Thank you. Exiting the system.")
                break
            else:
                print("Please enter a menu number from 1 to 8.")
        except (ValueError, FileNotFoundError) as error:
            print("Input / data error:", error)
        except Exception as error:
            print("Operation could not be completed:", error)

if __name__ == "__main__":
    main()
