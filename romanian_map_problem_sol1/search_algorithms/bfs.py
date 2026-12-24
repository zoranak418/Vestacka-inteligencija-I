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
            return [] # Ako je početno stanje ciljno stanje, vraća praznu listu akcija
        queue = deque([node]) # Kreira red sa pocetnim cvorom
        visited: set[State] = set() # Kreira prazan skup, ciji ce elementi biti tipa State
    
        while len(queue) > 0: # Dok god red nije prazan
            node = queue.popleft() # Uklanja prvi element iz reda
            visited.add(node.state) # Dodaje stanje cvor u poseceni skup
            for action in self.problem.actions_function.actions(node.state): # Iterira kroz sve moguce akcije
                next_state = self.problem.result_function.result(node.state, action) # Dobija sledece stanje
                next_node = Node(next_state, node, action) # Kreira novi cvor
                if next_state not in visited and next_state not in map(lambda n: n.state, queue): # Proverava da li je stanje vec poseceno ili u redu
                    if self.problem.goal_test.is_goal_state(next_state): # Ako je sledece stanje ciljno stanje
                        return self.solution(next_node) # Vraca resenje
                    queue.append(next_node) # Dodaje sledeci cvor u red
                   
        # Kada je ciljno stanje nemoguće dostići
        return []