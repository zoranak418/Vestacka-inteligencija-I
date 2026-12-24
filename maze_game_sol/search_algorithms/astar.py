from typing import List
import heapq

from .search import Search
from .interfaces import Action
from .node import AStarNode

class AStar(Search):
    """Rešavanje problema A zvezda algoritmom."""

    def __init__(self, problem):
        assert problem.is_informed, "Problem mora biti informisane pretrage."
        self.problem = problem
        self.num_visited = 0

    def search(self) -> List[Action]:
        first_node = AStarNode(self.problem.initial_state)
        
        if self.problem.goal_test_function.is_goal_state(self.problem.initial_state):
            self.num_visited = 1
            return []
        
        queue = []
        heapq.heappush(queue, first_node)
        visited = set()
        
        while queue:
            node = heapq.heappop(queue)
            if (self.problem.goal_test_function.is_goal_state(node.state)):
                self.num_visited = len(visited) + 1
                return self.solution(node)
            visited.add(node.state)
            for action in self.problem.actions_function.actions(node.state):
                child_state = self.problem.result_function.result(node.state, action)
                step_cost = self.problem.step_cost_function.cost(node.state, action, child_state)
                heuristic_value = self.problem.heuristic_function.h(child_state)
                child_node = AStarNode(child_state, node, action, step_cost, heuristic_value)
                if child_state not in visited:
                    heapq.heappush(queue, child_node)
        
        # Kada je ciljno stanje nemoguće dostići
        self.num_visited = len(visited)
        return []