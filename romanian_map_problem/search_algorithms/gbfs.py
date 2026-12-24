from typing import List
import heapq

from .search import Search
from .interfaces import Action
from .node import GBFSNode

class GBFS(Search):
    """Rešavanje problema pretrage GBFS algoritmom."""

    def __init__(self, problem):
        assert problem.is_informed, "Problem mora biti informisan."                 
        self.problem = problem

    def search(self) -> List[Action]:
        #TODO
        
        # Kada je ciljno stanje nemoguće dostići
        return None