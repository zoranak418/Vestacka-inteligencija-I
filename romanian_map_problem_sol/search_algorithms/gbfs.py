from typing import List
from .search import Search
from .interfaces import Action, State
from .node import GBFSNode
from .problem import Problem
import heapq

class GBFS(Search[State, Action]):
    """Rešavanje problema pretrage GBFS (Greedy Best-First Search) algoritmom."""

    def __init__(self, problem: Problem[State, Action]):
        assert problem.is_informed, "Problem mora biti informisan."                 
        self.problem = problem

    def search(self) -> List[Action]:
        node = GBFSNode(self.problem.initial_state)
        
        if self.problem.goal_test.is_goal_state(node.state):
            return []
        
        # Red prioriteta čuva čvorove koje tek treba obraditi.
        queue = []
        heapq.heappush(queue, node)
        # Skup stanja koja su već obrađena.
        visited: set[State] = set()
    
        while queue:
            # Uzimamo čvor sa najboljom (najmanjom) heurističkom vrednošću. U ovom slučaju, čvor najbliži cilju vazdušnom linijom.
            node = heapq.heappop(queue)
            # Ako je izvučeni čvor cilj, vraćamo putanju do njega.
            if self.problem.goal_test.is_goal_state(node.state):
                return self.solution(node)
            visited.add(node.state)
            # Razmatramo sve akcije koje su moguće iz trenutnog stanja (čvora).
            for action in self.problem.actions_function.actions(node.state):
                # Primena akcije daje stanje susednog čvora.
                child_state = self.problem.result_function.result(node.state, action)
                # Heuristika procenjuje koliko je novo stanje blizu cilja.
                heuristic_function = self.problem.heuristic_function.h(child_state)
                # Pravimo čvor i povezujemo ga sa roditeljem radi rekonstrukcije putanje.
                child_node = GBFSNode(child_state, node, action, heuristic_function)
                # Ne stavljamo ponovo u red stanje koje je već obrađeno.
                if child_state not in visited:
                    heapq.heappush(queue, child_node)
        
        # Kada je ciljno stanje nemoguće dostići
        return []