# Smart Delivery Route Optimization System

**Student Name:** Imraan Raja  
**Roll Number:** 2601560035

**MCA Capstone | Python | Intermediate level**

## Run the project
1. Extract the ZIP file.
2. Open this folder in VS Code or a terminal.
3. Make sure Python 3.9+ is installed.
4. Run `python main.py` (Linux may use `python3 main.py`).
5. Optional graph image support: `pip install -r requirements.txt`.

## Five Python files
- `main.py` — menu and integration of every module; reads the CSV files.
- `graph.py` — delivery locations and roads using an adjacency list.
- `shortest_path.py` — Dijkstra shortest-path algorithm.
- `scheduler.py` — greedy schedule using a min-heap priority queue.
- `visualization.py` — route graph drawing and graph-size benchmark.

## Menu
1. Display network
2. Find shortest route
3. Display greedy delivery schedule
4. Add delivery request
5. Visualize network
6. Benchmark different graph sizes
7. Run validation tests
8. Exit

## Sample route
From `Warehouse` to `G`, a shortest route is:
`Warehouse -> A -> C -> D -> E -> F -> G` = **17 km**.

## Data structures and complexity
- Adjacency-list graph: O(V + E) storage.
- Dijkstra with binary min-heap: O((V + E) log V) time.
- Delivery min-heap insertion: O(log D).
- Displaying a sorted schedule: O(D log D).

## Greedy scheduling rule
Priority 1 is most urgent and priority 5 is least urgent. If two requests have the same priority, the earlier deadline is scheduled first. This is a clear educational heuristic; it is not a complete multi-vehicle routing optimizer.

## Validation
Use menu option 7 to check shortest route, same-node boundary case, disconnected nodes, unknown locations, negative distance and invalid priority.

## Submission checklist
- Submit the complete folder, not only one `.py` file.
- Keep both CSV files inside the `data` folder.
- Include the PDF report.
- Capture your own screenshots after running the program.
- Upload the folder/repository to GitHub and submit its link on ZOSIMA.

**Note:** Benchmark times depend on the computer. Record the values from your own run rather than copying illustrative values.
