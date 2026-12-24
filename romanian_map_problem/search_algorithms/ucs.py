from typing import List

from .search import Search
from .interfaces import Action
from .node import UCSNode
import heapq


class UCS(Search):
    """Rešavanje problema pretrage UCS algoritmom."""

    def __init__(self, problem):
        self.problem = problem

    def search(self) -> List[Action]:
        #TODO
        
        # Kada je ciljno stanje nemoguće dostići
        return []