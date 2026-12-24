from typing import List
from .search import Search
from .interfaces import Action, State
from .node import Node
from .problem import Problem
from collections import deque

class BFS(Search[State, Action]):
    """Rešavanje problema pretrage BFS algoritmom."""

    def __init__(self, problem: Problem[State, Action]):
        self.problem = problem

    def search(self) -> List[Action]:
        node = Node(self.problem.initial_state)
        if self.problem.goal_test.is_goal_state(node.state):
            return []
        queue = deque([node])
        visited: set[State] = set()
    
        while len(queue) > 0:
            node = queue.popleft()
            visited.add(node.state)
            for action in self.problem.actions_function.actions(node.state):
                next_state = self.problem.result_function.result(node.state, action)
                next_node = Node(next_state, node, action)
                if next_state not in visited and next_state not in map(lambda n: n.state, queue):
                    if self.problem.goal_test.is_goal_state(next_state):
                        return self.solution(next_node)
                    queue.append(next_node)
                   
        # Kada je ciljno stanje nemoguće dostići
        return []