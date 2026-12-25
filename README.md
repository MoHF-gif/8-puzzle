# 8-Puzzle Solver

## Project Description
This project solves the 8-Puzzle problem using different Artificial Intelligence search algorithms. The puzzle consists of a 3×3 grid containing eight numbered tiles and one empty space. The goal is to arrange the tiles in the correct order.

## Implemented Algorithms
- Breadth-First Search (BFS)
- Depth-First Search (DFS)
- Iterative Deepening Search (IDS)
- Depth-Limited Search (DLS)
- Uniform Cost Search (UCS)
- Greedy Best-First Search

## Shared Functions
- `get_neighbors()`: Generates all possible next states.
- `random_state()`: Generates a random starting state.
- `reconstruct_path()`: Reconstructs the solution path.
- `print_path()`: Displays the solution steps.
- `h_manhattan()`: Calculates the Manhattan Distance heuristic.

## Requirements
- Python 3
- Built-in Python libraries: time, collections, random, heapq

## How to Run
1. Download or clone the repository.
2. Open the project folder.
3. Run the following command:

```bash
python app.py
```

## Output
The program displays:
- Execution Time
- Nodes Expanded
- Path Length
- Solution Steps

## Project Goal
The goal is to implement and study different search algorithms and understand how they solve the 8-Puzzle problem.
