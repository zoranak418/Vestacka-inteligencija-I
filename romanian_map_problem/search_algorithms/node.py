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
            step_cost (float): Cena akcije iz roditeljskog čvora ka trenutnom čvoru.
        """
        self.state = state
        self.parent_node = parent_node
        self.action = action

    def __lt__(self, other):
        raise NotImplementedError

class UCSNode(Node):
    def __init__(self, state: State, parent_node = None, action: Optional[Action] = None, step_cost: Optional[float] = 0):
        super().__init__(state, parent_node, action)
        self.path_cost = parent_node.path_cost + step_cost if parent_node is not None else step_cost

    def __lt__(self, other):
        return self.path_cost < other.path_cost 
    
class GBFSNode(Node):
    def __init__(self, state: State, parent_node = None, action: Optional[Action] = None, 
                 heuristic_value: Optional[float] = 0):
        super().__init__(state, parent_node, action)
        #TODO definisati promenljivu koja će čuvati vrednost heurističke funkcije

    def __lt__(self, other):
         #TODO provera da li je funkcija evaluacije jednog stanja manja od druge (za potrebe prioritetnog reda)
        pass
    
class AStarNode(Node):
    def __init__(self, state: State, parent_node = None, action: Optional[Action] = None, 
                 step_cost: Optional[float] = 0, heuristic_value: Optional[float] = 0):
        super().__init__(state, parent_node, action)
        #Pored promenljive za vrednost heurističke funkcije, definisati i cenu puta, 
        # obzirom da je funkcija evaluacije f(n) = h(n) + g(n)-cena putanje
        pass

    def __lt__(self, other):
         #TODO napomena: funkcija evaluacije ovde uzima u obzir i cenu putanja do n-tog stanja, ne samo heuristiku
        pass
    