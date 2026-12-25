import time
from collections import deque
import random
import heapq


Goal_state=(1,2,3,
      4,5,6,
      7,8,0)

def get_neighbors(state):
    neighbors=[]
    i=state.index(0)
    row,col=divmod(i,3)

    directions=[
        (-1,0),           #up
        (1,0),            #down
        (0,1),            #right
        (0,-1)            #left
    ]
    for dr,dc in directions:
        new_r=row+dr
        new_c=col+dc
        if 0<=new_r<3 and 0<=new_c<3:
            j=new_r*3+new_c
            Nstate=list(state)
            Nstate[i],Nstate[j]=Nstate[j],Nstate[i]
            neighbors.append(tuple(Nstate))
    return neighbors


def random_state(steps=10):
    state=Goal_state
    for _ in range(steps):
        state= random.choice( get_neighbors(state))

    return state

def reconstruct_path(parent,state):
    path=[]
    while state is not None:
        path.append(state)
        state=parent[state]
    path.reverse()
    return path

def print_path(path):
    if path is None:
        print("there is not sulotion")
        return
    for step,state in enumerate(path):
        print("step",step)
        for r in range(3):
            line=""
            row=state[r*3:(r+1)*3]
            for element in row:
                if element !=0:
                    line +=str(element)+" "
                else:
                    line +="_ "
            print(line)
        print()

def bfs(start):
    queue = deque([start])
    parent = {start: None}
    visited = []

    while queue:
        current = queue.popleft()
        visited.append(current)
        if current == Goal_state:
            return visited, reconstruct_path(parent, current)
        for neighbor in get_neighbors(current):
            if neighbor not in parent:
                parent[neighbor] = current
                queue.append(neighbor)
    return visited, None

def ucs(start):

    queue = [(0, start)]
    parent = {start: None}
    visited = []

    best_cost = {start: 0}

    while queue:
        cost, current = heapq.heappop(queue)
        if cost > best_cost[current]:

            continue
        visited.append(current)

        if current == Goal_state:
            path = []
            while current is not None:

                path.append(current)
                current = parent[current]

            return visited, path[::-1]
        for neighbor in get_neighbors(current):
            new_cost = cost + 1

            if neighbor not in best_cost or new_cost < best_cost[neighbor]:
                best_cost[neighbor] = new_cost
                parent[neighbor] = current
                heapq.heappush(queue, (new_cost, neighbor))

    return visited, None

def dfs(start):
    frontier = [start]
    parent = {start: None}
    visited_order = []

    while frontier:
        state = frontier.pop()
        visited_order.append(state)

        if state == Goal_state:
            return visited_order, reconstruct_path(parent, state)

        for nxt in get_neighbors(state):
            if nxt not in parent:
                parent[nxt] = state
                frontier.append(nxt)

    return visited_order, None

def dls(start, limit=10):
    frontier = [start]
    parent = {start: None}
    depth = {start: 0}
    visited_order = []

    while frontier:
        state = frontier.pop()
        visited_order.append(state)
        if state == Goal_state:
            return visited_order, reconstruct_path(parent, state)

        if depth[state] >= limit:
            continue

        for nxt in get_neighbors(state):
            new_depth = depth[state] + 1
            if nxt not in depth or new_depth < depth[nxt]:
                parent[nxt] = state
                depth[nxt] = new_depth
                frontier.append(nxt)

    return visited_order, None


def ids(start, max_depth=31):
    all_visited = []
    for limit in range(max_depth + 1):
        visited, path = dls(start, limit)
        all_visited += visited
        if path is not None:
            return all_visited, path
    return all_visited, None





def h_manhattan(state):
    total = 0
    for i, tile in enumerate(state):
        if tile != 0:
            goal_i = Goal_state.index(tile)
            total += abs(i // 3 - goal_i // 3) + abs(i % 3 - goal_i % 3)
    return total

def greedy(start):
    frontier = [(h_manhattan(start), start)]
    parent = {start: None}
    visited_order = []

    while frontier:
        h, state = heapq.heappop(frontier)
        visited_order.append(state)

        if state == Goal_state:
            return visited_order, reconstruct_path(parent, state)

        for nxt in get_neighbors(state):
            if nxt not in parent:
                parent[nxt] = state
                heapq.heappush(frontier, (h_manhattan(nxt), nxt))

    return visited_order, None



algorithm=greedy
start =random_state()
t=time.time()
visited,path=algorithm(start)

print("the algorithm is ",algorithm.__name__)
print(f"time: {time.time() - t:.6f} s")
print("nodes expanded :", len(visited))
print("path length:", len(path )-1,"moves")
print(f"time: {time.time() - t:.6f} s")
print()
print_path(path)
