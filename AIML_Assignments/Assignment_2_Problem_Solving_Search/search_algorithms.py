"""
AIML Practical Assignment 2: Problem Solving through Search
Evaluate the performance of various algorithms (Uninformed, Informed,
Local Search and Constraint Satisfaction) of problem solving through Search.

Name: Haider Shikalgar
"""
import heapq
import time
import random
from collections import deque


# -------------------------------------------------------
# Generic graph search framework for path-finding
# -------------------------------------------------------
class GraphProblem:
    def __init__(self, start, goal, graph, heuristic=None):
        self.start = start
        self.goal = goal
        self.graph = graph  # dict: node -> list of (neighbor, cost)
        self.heuristic = heuristic or (lambda x: 0)

    def is_goal(self, state):
        return state == self.goal

    def get_successors(self, state):
        return self.graph.get(state, [])


# ---------------- Uninformed Search --------------------
def bfs(problem: GraphProblem):
    frontier = deque([problem.start])
    parent = {problem.start: None}
    explored = set()
    nodes_expanded = 0

    while frontier:
        state = frontier.popleft()
        nodes_expanded += 1

        if problem.is_goal(state):
            return reconstruct_path(parent, state), nodes_expanded

        explored.add(state)

        for neighbor, cost in problem.get_successors(state):
            if neighbor not in explored and neighbor not in frontier:
                parent[neighbor] = state
                frontier.append(neighbor)

    return None, nodes_expanded


def dfs(problem: GraphProblem, max_depth=1000):
    stack = [(problem.start, 0)]
    parent = {problem.start: None}
    explored = set()
    nodes_expanded = 0

    while stack:
        state, depth = stack.pop()
        nodes_expanded += 1

        if problem.is_goal(state):
            return reconstruct_path(parent, state), nodes_expanded

        if depth < max_depth:
            explored.add(state)
            for neighbor, cost in reversed(problem.get_successors(state)):
                if neighbor not in explored:
                    parent[neighbor] = state
                    stack.append((neighbor, depth + 1))

    return None, nodes_expanded


def uniform_cost_search(problem: GraphProblem):
    frontier = []
    heapq.heappush(frontier, (0, problem.start))
    parent = {problem.start: None}
    cost_so_far = {problem.start: 0}
    nodes_expanded = 0

    while frontier:
        current_cost, state = heapq.heappop(frontier)
        nodes_expanded += 1

        if problem.is_goal(state):
            return reconstruct_path(parent, state), nodes_expanded

        for neighbor, step_cost in problem.get_successors(state):
            new_cost = current_cost + step_cost
            if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:
                cost_so_far[neighbor] = new_cost
                parent[neighbor] = state
                heapq.heappush(frontier, (new_cost, neighbor))

    return None, nodes_expanded


# ---------------- Informed Search (A*) -----------------
def astar_search(problem: GraphProblem):
    frontier = []
    start_h = problem.heuristic(problem.start)
    heapq.heappush(frontier, (start_h, 0, problem.start))
    parent = {problem.start: None}
    g_cost = {problem.start: 0}
    nodes_expanded = 0

    while frontier:
        f, current_g, state = heapq.heappop(frontier)
        nodes_expanded += 1

        if problem.is_goal(state):
            return reconstruct_path(parent, state), nodes_expanded

        for neighbor, step_cost in problem.get_successors(state):
            new_g = current_g + step_cost
            if neighbor not in g_cost or new_g < g_cost[neighbor]:
                g_cost[neighbor] = new_g
                parent[neighbor] = state
                f_new = new_g + problem.heuristic(neighbor)
                heapq.heappush(frontier, (f_new, new_g, neighbor))

    return None, nodes_expanded


# ---------------- Helper for reconstructing path -------
def reconstruct_path(parent, state):
    path = []
    while state is not None:
        path.append(state)
        state = parent[state]
    path.reverse()
    return path


# -------------------------------------------------------
# Local Search: N-Queens with Hill Climbing
# -------------------------------------------------------
def n_queens_hill_climbing(n=8, max_steps=1000):
    """
    Local search using hill climbing for N-Queens.
    Each state is a list where index = column, value = row of the queen.
    """
    # Random initial state
    state = [random.randint(0, n - 1) for _ in range(n)]

    def conflicts(state):
        """Number of pairs of queens attacking each other."""
        attacks = 0
        for i in range(n):
            for j in range(i + 1, n):
                if state[i] == state[j] or abs(state[i] - state[j]) == abs(i - j):
                    attacks += 1
        return attacks

    def get_neighbors(state):
        neighbors = []
        for col in range(n):
            for row in range(n):
                if state[col] != row:
                    new_state = list(state)
                    new_state[col] = row
                    neighbors.append(new_state)
        return neighbors

    current_conflicts = conflicts(state)
    steps = 0

    while steps < max_steps and current_conflicts > 0:
        neighbors = get_neighbors(state)
        best_state = state
        best_conflicts = current_conflicts

        for neighbor in neighbors:
            c = conflicts(neighbor)
            if c < best_conflicts:
                best_conflicts = c
                best_state = neighbor

        if best_conflicts >= current_conflicts:
            # Local optimum reached
            break

        state = best_state
        current_conflicts = best_conflicts
        steps += 1

    return state, current_conflicts, steps


# -------------------------------------------------------
# CSP: Map Coloring with Backtracking + MRV
# -------------------------------------------------------
class CSP:
    def __init__(self, variables, domains, neighbors, constraints):
        self.variables = variables
        self.domains = domains
        self.neighbors = neighbors
        self.constraints = constraints


def backtracking_search(csp: CSP):
    def is_complete(assignment):
        return len(assignment) == len(csp.variables)

    def is_consistent(var, value, assignment):
        for neighbor in csp.neighbors[var]:
            if neighbor in assignment and not csp.constraints(var, value, neighbor, assignment[neighbor]):
                return False
        return True

    def select_unassigned_variable(assignment):
        # MRV heuristic: choose variable with minimum remaining values
        unassigned = [v for v in csp.variables if v not in assignment]
        return min(unassigned, key=lambda var: len(csp.domains[var]))

    def order_domain_values(var, assignment):
        # Simple: return domain as-is (could implement LCV)
        return csp.domains[var]

    def backtrack(assignment):
        if is_complete(assignment):
            return assignment

        var = select_unassigned_variable(assignment)

        for value in order_domain_values(var, assignment):
            if is_consistent(var, value, assignment):
                assignment[var] = value
                result = backtrack(assignment)
                if result is not None:
                    return result
                del assignment[var]

        return None

    return backtrack({})


# Example CSP: Australia map coloring
def australia_csp():
    variables = ["WA", "NT", "SA", "Q", "NSW", "V", "T"]
    domains = {v: ["red", "green", "blue"] for v in variables}

    neighbors = {
        "WA": ["NT", "SA"],
        "NT": ["WA", "SA", "Q"],
        "SA": ["WA", "NT", "Q", "NSW", "V"],
        "Q": ["NT", "SA", "NSW"],
        "NSW": ["Q", "SA", "V"],
        "V": ["SA", "NSW"],
        "T": []
    }

    def constraints(A, a, B, b):
        # Adjacent regions must have different colors
        if B in neighbors[A]:
            return a != b
        return True

    return CSP(variables, domains, neighbors, constraints)


# -------------------------------------------------------
# Demo for performance comparison
# -------------------------------------------------------
def demo_graph_problem():
    # Simple weighted graph for demonstration
    graph = {
        "A": [("B", 1), ("C", 4)],
        "B": [("D", 2), ("E", 5)],
        "C": [("F", 3)],
        "D": [("G", 1)],
        "E": [("G", 2)],
        "F": [("G", 5)],
        "G": []
    }

    # Heuristic: straight-line guess to goal (just an example)
    heuristic = {
        "A": 7,
        "B": 6,
        "C": 5,
        "D": 2,
        "E": 1,
        "F": 4,
        "G": 0
    }

    problem = GraphProblem("A", "G", graph, heuristic=lambda x: heuristic[x])

    print("=== Uninformed Search ===")
    for name, func in [("BFS", bfs), ("DFS", dfs), ("Uniform Cost Search", uniform_cost_search)]:
        start = time.time()
        path, expanded = func(problem)
        end = time.time()
        print(f"{name}: path = {path}, nodes expanded = {expanded}, time = {end - start:.6f}s")

    print("\n=== Informed Search (A*) ===")
    start = time.time()
    path, expanded = astar_search(problem)
    end = time.time()
    print(f"A*: path = {path}, nodes expanded = {expanded}, time = {end - start:.6f}s")


def demo_local_search():
    print("\n=== Local Search (N-Queens Hill Climbing) ===")
    n = 8
    start = time.time()
    solution, conflicts, steps = n_queens_hill_climbing(n)
    end = time.time()
    print(f"N={n}, solution={solution}")
    print(f"Conflicts={conflicts}, steps={steps}, time={end - start:.6f}s")


def demo_csp():
    print("\n=== CSP (Australia Map Coloring) ===")
    csp = australia_csp()
    start = time.time()
    solution = backtracking_search(csp)
    end = time.time()
    print(f"Solution = {solution}, time = {end - start:.6f}s")


if __name__ == "__main__":
    demo_graph_problem()
    demo_local_search()
    demo_csp()
