from typing import Optional

from .interfaces import State, Action

class Node:
    """Klasa koja predstavlja čvor u stablu pretrage."""

    def __init__(self, state: State, parent_node = None, action: Optional[Action] = None):
        """Inicijalizacija čvora.
        Params:
            state (State): Trenutno stanje.
            parent_node (Node): Roditelj čvora (koren ima vrednost None).
            action (Action): Akcija koja je primenjena na roditelj čvor da bi se došlo do trenutnog čvora.
        """
        self.state = state
        self.parent_node = parent_node
        self.action = action

    def __lt__(self, other):
        raise NotImplementedError
    
class GBFSNode(Node):
    def __init__(self, state: State, parent_node = None, action: Optional[Action] = None, 
                 heuristic_value: Optional[float] = 0):
        """Inicijalizacija čvora.
        Params:
            state (State): Trenutno stanje.
            parent_node (Node): Roditelj čvora (koren ima vrednost None).
            action (Action): Akcija koja je primenjena na roditelj čvor da bi se došlo do trenutnog čvora.
            heuristic_value (float): Vrednost heurističke funkcije za čvor.
        """
        super().__init__(state, parent_node, action)
        self.heuristic_value = heuristic_value

    def __lt__(self, other):
        return self.heuristic_value < other.heuristic_value
    
class AStarNode(Node):
    def __init__(self, state: State, parent_node = None, action: Optional[Action] = None, 
                 step_cost: Optional[float] = 0, heuristic_value: Optional[float] = 0):
        """Inicijalizacija čvora.
        Params:
            state (State): Trenutno stanje.
            parent_node (Node): Roditelj čvora (koren ima vrednost None).
            action (Action): Akcija koja je primenjena na roditelj čvor da bi se došlo do trenutnog čvora.
            step_cost (float): Cena akcije iz roditeljskog čvora ka trenutnom čvoru.
            heuristic_value (float): Vrednost heurističke funkcije za čvor.
        """
        super().__init__(state, parent_node, action)
        if parent_node is None:
            self.path_cost = 0
        else:
            self.path_cost = parent_node.path_cost + step_cost
        self.heuristic_value = heuristic_value
        self.f = self.path_cost + self.heuristic_value

    def __lt__(self, other):
        return self.f < other.f
    