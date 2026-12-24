from typing import List
from .search import Search
from .interfaces import Action, State
from .node import AStarNode
from .problem import Problem
import heapq

class AStar(Search[State, Action]):
    """Rešavanje problema pretrage A* algoritmom."""

    def __init__(self, problem: Problem[State, Action]):
        assert problem.is_informed, "Problem mora biti informisan."                 
        self.problem = problem
        # Takođe treba da brojimo i koliko smo stanja istražili.
        self.num_visited = 0

    def search(self) -> List[Action]:
        first_node = AStarNode(self.problem.initial_state)
        
        if self.problem.goal_test_function.is_goal_state(first_node.state):
            self.num_visited = 1
            return []
        
        queue = []
        heapq.heappush(queue, first_node)
        visited: set[State] = set()
    
        while queue:
            node = heapq.heappop(queue)
            if self.problem.goal_test_function.is_goal_state(node.state):
                self.num_visited = len(visited) + 1
                return self.solution(node)
            visited.add(node.state)
            for action in self.problem.actions_function.actions(node.state):
                child_state = self.problem.result_function.result(node.state, action)
                step_cost = self.problem.step_cost_function.cost(node.state, action, child_state)
                heuristic_function = self.problem.heuristic_function.h(child_state)
                child_node = AStarNode(child_state, node, action, step_cost, heuristic_function)
                if child_state not in visited:
                    heapq.heappush(queue, child_node)

        # Kada je ciljno stanje nemoguće dostići
        self.num_visited = len(visited)
        return []