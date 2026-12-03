"""Greedy delivery scheduling supported by a priority queue (min-heap)."""
import heapq
from dataclasses import dataclass, field

@dataclass(order=True)
class Delivery:
    # Smaller priority number means more urgent.
    priority: int
    deadline: int
    delivery_id: int
    customer: str = field(compare=False)
    destination: str = field(compare=False)

    def __init__(self, delivery_id, customer, destination, priority, deadline):
        if not customer.strip() or not destination.strip():
            raise ValueError("Customer and destination are required.")
        if priority < 1 or priority > 5:
            raise ValueError("Priority must be from 1 to 5.")
        if deadline < 0 or deadline > 23:
            raise ValueError("Deadline must be an hour from 0 to 23.")
        self.priority = priority
        self.deadline = deadline
        self.delivery_id = delivery_id
        self.customer = customer.strip()
        self.destination = destination.strip()

class DeliveryScheduler:
    def __init__(self):
        self._queue = []

    def add(self, delivery):
        heapq.heappush(self._queue, delivery)

    def schedule(self):
        # Return a sorted view without removing the original pending requests.
        return sorted(self._queue)

    def next_delivery(self):
        if not self._queue:
            return None
        return heapq.heappop(self._queue)
