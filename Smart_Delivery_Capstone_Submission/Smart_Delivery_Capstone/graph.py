"""Weighted undirected graph using an adjacency list."""
class DeliveryGraph:
    def __init__(self):
        self.adjacency = {}

    def add_location(self, name):
        name = name.strip()
        if not name:
            raise ValueError("Location name cannot be empty.")
        self.adjacency.setdefault(name, [])

    def add_road(self, source, destination, distance):
        source, destination = source.strip(), destination.strip()
        if not source or not destination:
            raise ValueError("Both road endpoints are required.")
        if source == destination:
            raise ValueError("A road must connect two different locations.")
        if distance <= 0:
            raise ValueError("Road distance must be greater than zero.")
        self.add_location(source)
        self.add_location(destination)
        self._add_or_update(source, destination, float(distance))
        self._add_or_update(destination, source, float(distance))

    def _add_or_update(self, source, destination, distance):
        for index, (neighbor, _) in enumerate(self.adjacency[source]):
            if neighbor == destination:
                self.adjacency[source][index] = (destination, distance)
                return
        self.adjacency[source].append((destination, distance))

    def display(self):
        print("\nDELIVERY NETWORK (Adjacency List)")
        for location in sorted(self.adjacency):
            roads = ", ".join(
                f"{place} ({km:g} km)"
                for place, km in sorted(self.adjacency[location])
            )
            print(f"{location}: {roads or 'No roads'}")

    def road_count(self):
        return sum(len(roads) for roads in self.adjacency.values()) // 2
