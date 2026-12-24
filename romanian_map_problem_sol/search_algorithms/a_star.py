from typing import List
from .search import Search
from .interfaces import Action, State
from .node import AStarNode
from .problem import Problem
import heapq

class AStar(Search[State, Action]):
    """Rešavanje problema pretrage A* algoritmom."""

    def __init__(self, problem: Problem[State, Action]):
        assert problem.is_informed, "Problem mora biti informisan"                 
        self.problem = problem

    def search(self) -> List[Action]:
        node = AStarNode(self.problem.initial_state)
        
        if self.problem.goal_test.is_goal_state(node.state):
            return []
        
        queue = []
        heapq.heappush(queue, node)
        visited: set[State] = set()
    
        while queue:
            node = heapq.heappop(queue)
            if self.problem.goal_test.is_goal_state(node.state):
                return self.solution(node)
            visited.add(node.state)
            for action in self.problem.actions_function.actions(node.state): # Razmotri sve akcije dostupne iz trenutnog stanja.
                child_state = self.problem.result_function.result(node.state, action) # Odredi stanje koje nastaje primenom akcije.
                step_cost = self.problem.step_cost_function.cost(node.state, action, child_state) # Izračunaj cenu prelaska i heurističku procenu za novo stanje.
                heuristic_function = self.problem.heuristic_function.h(child_state)
                child_node = AStarNode(child_state, node, action, step_cost, heuristic_function)# Napravi čvor koji pamti stanje, roditelja, akciju i troškove.
                if child_state not in visited: # Dodaj neposеćeno stanje u red sa prioritetom.
                    heapq.heappush(queue, child_node)

        # Kada je ciljno stanje nemoguće dostići
        return []