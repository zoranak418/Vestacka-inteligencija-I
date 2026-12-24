from typing import List
from .search import Search
from .interfaces import Action, State
from .node import UCSNode
from .problem import Problem
import heapq

class UCS(Search[State, Action]):
    """Rešavanje problema pretrage UCS algoritmom."""

    def __init__(self, problem: Problem[State, Action]):
        self.problem = problem

    def search(self) -> List[Action]:
        node = UCSNode(self.problem.initial_state)
        if self.problem.goal_test.is_goal_state(node.state):
            return []
        queue = []
        heapq.heappush(queue, node)
        visited: set[State] = set()
    
        while queue:
            node = heapq.heappop(queue) # Uzimamo čvor sa najmanjom ukupnom cenom puta
            if self.problem.goal_test.is_goal_state(node.state):
                return self.solution(node)
            visited.add(node.state)
            for action in self.problem.actions_function.actions(node.state): # Prolazimo kroz sve moguće akcije iz trenutnog stanja
                next_state = self.problem.result_function.result(node.state, action) # Dobijamo sledeće stanje primenom akcije
                step_cost = self.problem.step_cost_function.cost(node.state, action, next_state) # Računamo trošak prelaska u sledeće stanje
                next_node = UCSNode(next_state, node, action, step_cost) # Kreiramo novi čvor za sledeće stanje
                if next_state not in visited: # Ako sledeće stanje nije posećeno, dodajemo ga u red prioriteta
                    heapq.heappush(queue, next_node)
        
        # Kada je ciljno stanje nemoguće dostići
        return []